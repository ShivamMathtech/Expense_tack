from datetime import date

def month_str(dt: date) -> str:
    return dt.strftime("%Y-%m")

def currency(x):
    return f"₹{x:,.2f}"
