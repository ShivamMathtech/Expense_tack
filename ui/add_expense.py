import streamlit as st
import pandas as pd
from datetime import date
from core.expense import add_expense, get_expenses
from core.utils import currency

def render_add_expense(tab):
    with tab:
        user = st.session_state.logged_in_user

        st.subheader("Add Expense")

        with st.form("add_expense_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            date_input = col1.date_input("Date", value=date.today())
            category = col2.selectbox("Category", ["Food", "Transport", "Bills", "Shopping", "Health", "Other"])
            description = st.text_input("Description")
            amount = st.number_input("Amount (₹)", min_value=0.0, step=0.01)
            submitted = st.form_submit_button("Add Expense")

            if submitted:
                add_expense(user["id"], str(date_input), category, description, amount)
                st.success("✅ Expense added!")

        st.divider()
        st.subheader("Recent Expenses")
        df = get_expenses(user["id"])
        if not df.empty:
            st.dataframe(df[["date", "category", "description", "amount"]].head(10), use_container_width=True)
            total = df["amount"].sum()
            st.write(f"**Total recorded:** {currency(total)}")
        else:
            st.info("No expenses yet.")
