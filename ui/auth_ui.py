import streamlit as st
from core.auth import create_user, verify_user

def render_auth_sidebar():
    if 'logged_in_user' not in st.session_state:
        st.session_state.logged_in_user = None

    st.sidebar.title("💸 Expense Tracker Pro")

    if st.session_state.logged_in_user is None:
        tab = st.sidebar.radio("Account", ["Login", "Register"])
        if tab == "Register":
            user = st.text_input("Username", key="new_user")
            pw = st.text_input("Password", type="password", key="new_pw")
            if st.button("Create Account"):
                if create_user(user, pw):
                    st.success("Account created! Please login.")
                else:
                    st.error("Username already exists.")
        else:
            user = st.text_input("Username", key="login_user")
            pw = st.text_input("Password", type="password", key="login_pw")
            if st.button("Login"):
                uid = verify_user(user, pw)
                if uid:
                    st.session_state.logged_in_user = {"id": uid, "username": user}
                    st.rerun()
                else:
                    st.error("Invalid credentials.")
    else:
        st.sidebar.success(f"Welcome {st.session_state.logged_in_user['username']}")
        if st.sidebar.button("Logout"):
            st.session_state.logged_in_user = None
            st.rerun()
