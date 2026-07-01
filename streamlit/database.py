from pathlib import Path
from langchain_community.utilities import SQLDatabase

DB_PATH = Path("data") / "csv_xlsx_sqldb.db"

db = SQLDatabase.from_uri(f"sqlite:///{DB_PATH}")