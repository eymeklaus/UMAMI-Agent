import os
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv

# Load .env locally (ignored on Streamlit Cloud)
load_dotenv()

# Use Streamlit secrets in the cloud, .env locally
OPENAI_API_KEY = st.secrets.get(
    "OPENAI_API_KEY",
    os.getenv("OPENAI_API_KEY")
)

# Database path relative to the project
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "csv_xlsx_sqldb.db"

if OPENAI_API_KEY is None:
    raise ValueError("OPENAI_API_KEY not found.")