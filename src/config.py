
from pathlib import Path
import os
from dotenv import load_dotenv
from sqlalchemy.engine import URL

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env", override=True)

RAW_DIR = ROOT_DIR / "data" / "raw"
REPORT_DIR = ROOT_DIR / "reports" / "excel"
LOG_DIR = ROOT_DIR / "logs"

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "5433"))
DB_NAME = os.getenv("DB_NAME", "opc_monitoring")
DB_USER = os.getenv("DB_USER", "opc_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "change_me")

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
)
