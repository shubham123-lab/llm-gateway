from sqlalchemy import text

from app.db.connection import load_sql


class RequestLogRepo:

    def __init__(self, db):
        self.db = db

    def add(self, app_name, prompt, model, input_tokens, output_tokens, from_cache, cost):
        with self.db.engine.begin() as conn:
            conn.execute(
                text(load_sql("request_logs/insert.sql")),
                {
                    "app_name": app_name,
                    "prompt": prompt,
                    "model": model,
                    "input_tokens": input_tokens,
                    "output_tokens": output_tokens,
                    "from_cache": from_cache,
                    "cost": cost,
                },
            )

    def stats(self):
        with self.db.engine.begin() as conn:
            rows = conn.execute(text(load_sql("request_logs/stats.sql"))).mappings().all()
        return [dict(row) for row in rows]