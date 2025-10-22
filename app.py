import streamlit as st
from core.database import init_db
from ui import auth_ui, dashboard, add_expense, reports, settings, theme

st.set_page_config(page_title="Expense Tracker Pro", layout="wide", page_icon="💼")

theme.inject_theme()
init_db()

st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/566/566312.png",
    use_container_width=True,
)
st.sidebar.title("💼 Expense Tracker Pro")
st.sidebar.markdown("---")

auth_ui.render_auth_sidebar()

if st.session_state.logged_in_user is None:
    st.stop()

st.markdown("<div class='header'>💰 Expense Dashboard</div>", unsafe_allow_html=True)
st.markdown("<div class='subheader'>Track your spending, budgets, and trends visually.</div>", unsafe_allow_html=True)

tabs = st.tabs([
    "📊 Dashboard",
    "➕ Add Expense",
    "📈 Reports",
    "⚙️ Settings",
])

dashboard.render_dashboard(tabs[0])
add_expense.render_add_expense(tabs[1])
reports.render_reports(tabs[2])
settings.render_settings(tabs[3])
