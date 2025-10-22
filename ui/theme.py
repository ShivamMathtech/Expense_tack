import streamlit as st

def inject_theme():
    st.markdown("""
        <style>
        /* Global reset */
        * {font-family: 'Inter', sans-serif;}

        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background: linear-gradient(135deg, #2E86DE 0%, #1B1F3B 100%);
            color: white;
        }
        .css-1d391kg {color: white !important;}
        .stMarkdown a {color: #F4D03F !important; text-decoration: none;}
        .stMarkdown a:hover {text-decoration: underline;}

        /* Metric cards */
        div[data-testid="stMetricValue"] {
            font-size: 1.8rem;
            font-weight: 600;
            color: #2E86DE;
        }
        div[data-testid="stMetricLabel"] {
            font-size: 1rem;
            color: #555;
        }

        /* Buttons */
        button {
            border-radius: 10px !important;
            font-weight: 600 !important;
        }

        /* Tabs header */
        div[role="tablist"] button {
            font-size: 1rem !important;
            border-radius: 10px !important;
            padding: 0.6rem 1rem !important;
            margin-right: 0.3rem !important;
        }

        /* Glass cards */
        .glass-card {
            background: rgba(255, 255, 255, 0.9);
            border-radius: 20px;
            padding: 20px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.05);
            backdrop-filter: blur(10px);
            transition: all 0.2s ease;
        }
        .glass-card:hover {
            box-shadow: 0 8px 30px rgba(0,0,0,0.1);
        }

        /* Header */
        .header {
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 10px;
            color: #1B1F3B;
        }
        .subheader {
            color: #555;
            font-size: 1.1rem;
            margin-bottom: 25px;
        }

        /* Tables */
        .stDataFrame {border-radius: 15px; overflow: hidden;}
        </style>
    """, unsafe_allow_html=True)
