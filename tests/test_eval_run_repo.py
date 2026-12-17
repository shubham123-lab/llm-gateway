from sqlalchemy import text

from app.db.connection import Database
from app.db.eval_run_repo import EvalRunRepo


def test_eval_run_saved(tmp_path):
    db = Database(f"sqlite:///{tmp_path}/test.db")   # har test ka apna naya, khaali DB
    db.create_tables()
    repo = EvalRunRepo(db)

    repo.add("gemini-3.5-flash", 20, 18, 90.0)

    with db.engine.connect() as conn:                # sirf padhna hai, to begin() nahi, connect()
        row = conn.execute(text("SELECT * FROM eval_runs")).mappings().first()

    assert row["model"] == "gemini-3.5-flash"
    assert row["total_questions"] == 20
    assert row["passed"] == 18
    assert row["pass_rate"] == 90.0
    assert row["id"] == 1                            # AUTOINCREMENT ne khud diya
    assert row["created_at"] is not None             # DEFAULT ne khud time daala