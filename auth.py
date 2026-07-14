import os
import pandas as pd

# File Excel untuk akun admin
ADMIN_DB = "akun_admin.xlsx"

KOLOM = ["Username", "Password"]

# Default akun admin jika file belum ada
DEFAULT_USERNAME = "admin"
DEFAULT_PASSWORD = "admin"


def buat_database_admin():
    """Membuat database akun admin Excel jika belum ada."""
    if not os.path.exists(ADMIN_DB):
        df = pd.DataFrame(
            [{"Username": DEFAULT_USERNAME, "Password": DEFAULT_PASSWORD}],
            columns=KOLOM,
        )
        df.to_excel(ADMIN_DB, index=False)


def login(username: str, password: str) -> bool:
    """Validasi username & password admin."""
    buat_database_admin()
    try:
        df = pd.read_excel(ADMIN_DB)
    except Exception:
        return False

    username = str(username).strip()
    password = str(password).strip()

    # Normalisasi string
    u = df["Username"].astype(str).str.strip()
    p = df["Password"].astype(str).str.strip()

    cocok = ((u == username) & (p == password)).any()
    return bool(cocok)

