import hashlib
from datetime import datetime
from .database import get_conn

SALT = b"expense_salt_v2"

def hash_password(password: str) -> str:
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), SALT, 100000)
    return dk.hex()

def create_user(username: str, password: str):
    conn = get_conn()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                  (username, hash_password(password), datetime.utcnow().isoformat()))
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def verify_user(username: str, password: str):
    conn = get_conn()
    c = conn.cursor()
    c.execute("SELECT id, password_hash FROM users WHERE username=?", (username,))
    row = c.fetchone()
    conn.close()
    if not row:
        return None
    user_id, pw_hash = row
    return user_id if hash_password(password) == pw_hash else None
