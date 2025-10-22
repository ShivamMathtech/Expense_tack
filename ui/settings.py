import streamlit as st
from datetime import date
from core.budget import set_month_budget, get_month_budget
from core.utils import month_str

def render_settings(tab):
    with tab:
        user = st.session_state.logged_in_user

        st.subheader("Budget Settings")

        current_month = month_str(date.today())
        st.write(f"Current month: **{current_month}**")

        current_budget = get_month_budget(user["id"], current_month)
        new_budget = st.number_input("Set monthly budget (₹)", min_value=0.0, value=current_budget or 0.0, step=100.0)

        if st.button("💾 Save Budget"):
            set_month_budget(user["id"], current_month, new_budget)
            st.success("Budget saved!")

        st.divider()
        st.subheader("Account Settings")
        st.write(f"👤 Logged in as: **{user['username']}**")
        if st.button("Logout"):
            st.session_state.logged_in_user = None
            st.rerun()
