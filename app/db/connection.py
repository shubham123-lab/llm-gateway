from pathlib import Path

from sqlalchemy import create_engine, text

SQL_DIR = Path(__file__).parent / "sql"


def load_sql(name):
    return (SQL_DIR / name).read_text()


class Database:

    def __init__(self, url="sqlite:///gateway.db"):
        self.engine = create_engine(url)

    def create_tables(self):
        with self.engine.begin() as conn:
            conn.execute(text(load_sql("request_logs/create.sql")))
            conn.execute(text(load_sql("cache/create.sql")))
            conn.execute(text(load_sql("eval_runs/create.sql")))