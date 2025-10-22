import streamlit as st
import plotly.express as px
from datetime import date
from core.expense import get_expenses
from core.budget import get_month_budget
from core.utils import month_str, currency

def render_dashboard(tab):
    with tab:
        user = st.session_state.logged_in_user
        df = get_expenses(user["id"])

        if df.empty:
            st.info("No expenses yet. Add one in the 'Add Expense' tab.")
            return

        this_month = month_str(date.today())
        df["month"] = df["date"].dt.strftime("%Y-%m")
        month_df = df[df["month"] == this_month]
        total_spent = month_df["amount"].sum()
        budget = get_month_budget(user["id"], this_month)
        percent = (total_spent / budget * 100) if budget else 0

        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Spent", currency(total_spent))
        c2.metric("Budget", currency(budget) if budget else "Not set")
        c3.metric("Remaining", currency(budget - total_spent) if budget else "N/A")
        st.markdown("</div>", unsafe_allow_html=True)

        if budget and percent > 100:
            st.error("🚨 You’ve exceeded your budget!")
        elif budget and percent > 80:
            st.warning("⚠️ You’ve reached 80% of your monthly budget!")

        if not month_df.empty:
            cat_sum = month_df.groupby("category")["amount"].sum().reset_index()
            fig1 = px.pie(cat_sum, names="category", values="amount",
                          title="Expenses by Category", color_discrete_sequence=px.colors.qualitative.Safe)
            fig1.update_traces(textinfo='percent+label')
            st.plotly_chart(fig1, use_container_width=True)

            daily = month_df.groupby("date")["amount"].sum().reset_index()
            fig2 = px.bar(daily, x="date", y="amount", title="Daily Spending Trend", color="amount",
                          color_continuous_scale="Blues")
            st.plotly_chart(fig2, use_container_width=True)
