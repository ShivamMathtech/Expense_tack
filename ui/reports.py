import streamlit as st
import pandas as pd
from core.expense import get_expenses
from datetime import datetime

def render_reports(tab):
    with tab:
        user = st.session_state.logged_in_user
        df = get_expenses(user["id"])

        st.subheader("Reports & Export")

        if df.empty:
            st.info("No data to show.")
            return

        df["date"] = pd.to_datetime(df["date"])

        # Date filter
        min_d, max_d = df["date"].min(), df["date"].max()
        start, end = st.date_input("Select Date Range", [min_d, max_d])

        mask = (df["date"] >= pd.to_datetime(start)) & (df["date"] <= pd.to_datetime(end))
        filtered = df.loc[mask]

        st.dataframe(filtered, use_container_width=True)

        st.write(f"Total: ₹{filtered['amount'].sum():,.2f}")

        # Export CSV
        csv = filtered.to_csv(index=False).encode("utf-8")
        st.download_button("📥 Download CSV", csv, "expenses_report.csv", "text/csv")
