import os
import oracledb
from dotenv import load_dotenv

load_dotenv()                                  # read settings from .env

def get_connection():
    # "Thin" mode: pure Python, no Oracle client install needed
    return oracledb.connect(
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        dsn=os.environ["DB_DSN"],
    )

if __name__ == "__main__":
    with get_connection() as conn:
        print("Connected to Oracle", conn.version)   # quick check
