from sqlalchemy import text

from app.db.connection import load_sql


class EvalRunRepo:

    def __init__(self, db):
        self.db = db

    def add(self, model, total_questions, passed, pass_rate):
        with self.db.engine.begin() as conn:
            conn.execute(
                text(load_sql("eval_runs/insert.sql")),
                {
                    "total_questions": total_questions,
                    "passed": passed,
                    "model": model,
                    "pass_rate": pass_rate,
                },
            )