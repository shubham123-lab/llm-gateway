from sqlalchemy import text
import threading
from sqlalchemy import text

from app.db.connection import load_sql
from app.llm.providers.base import LLMResponse
from app.db.connection import load_sql
from app.llm.providers.base import LLMResponse


class DbCache:

    def __init__(self, db):
        self.db = db
        self.hits = 0
        self.misses = 0
        self._lock = threading.Lock()

    def _normalize(self, prompt):
        return prompt.strip().lower()

    def get(self, prompt):
        key = self._normalize(prompt)
        with self.db.engine.begin() as conn:
            row = conn.execute(
                text(load_sql("cache/get.sql")), {"prompt_key": key}
            ).mappings().first()

        if row is None:
            with self._lock:
                self.misses += 1
            return None

        with self._lock:
            self.hits += 1
            
        return LLMResponse(
            text=row["text"],
            input_tokens=row["input_tokens"],
            output_tokens=row["output_tokens"],
            model=row["model"],
        )

    def set(self, prompt, response):
        key = self._normalize(prompt)
        with self.db.engine.begin() as conn:
            conn.execute(
                text(load_sql("cache/set.sql")),
                {
                    "prompt_key": key,
                    "text": response.text,
                    "model": response.model,
                    "input_tokens": response.input_tokens,
                    "output_tokens": response.output_tokens,
                },
            )