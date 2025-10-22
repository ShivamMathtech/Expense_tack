import pandas as pd
from datetime import datetime
from .database import get_conn

def add_expense(user_id, date, category, description, amount):
    conn = get_conn()
    c = conn.cursor()
    c.execute("INSERT INTO expenses (user_id, date, category, description, amount, created_at) VALUES (?, ?, ?, ?, ?, ?)",
              (user_id, date, category, description, amount, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

def get_expenses(user_id):
    conn = get_conn()
    df = pd.read_sql("SELECT * FROM expenses WHERE user_id=? ORDER BY date DESC", conn, params=(user_id,))
    conn.close()
    if not df.empty:
        df["date"] = pd.to_datetime(df["date"])
    return df

def delete_expense(user_id, expense_id):
    conn = get_conn()
    c = conn.cursor()
    c.execute("DELETE FROM expenses WHERE user_id=? AND id=?", (user_id, expense_id))
    conn.commit()
    conn.close()
