from datetime import datetime
from .database import get_conn

def set_month_budget(user_id, month, amount):
    conn = get_conn()
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO budgets (user_id, month, total_budget, created_at) VALUES (?, ?, ?, ?)",
              (user_id, month, amount, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

def get_month_budget(user_id, month):
    conn = get_conn()
    c = conn.cursor()
    c.execute("SELECT total_budget FROM budgets WHERE user_id=? AND month=?", (user_id, month))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None
