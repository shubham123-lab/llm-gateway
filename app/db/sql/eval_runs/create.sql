CREATE TABLE IF NOT EXISTS eval_runs(
    id                   INTEGER PRIMARY KEY AUTOINCREMENT,
    model                TEXT NOT NULL,
    total_questions      INTEGER NOT NULL,
    passed               INTEGER NOT NULL,
    pass_rate            REAL NOT NULL,
    created_at           TIMESTAMP DEFAULT CURRENT_TIMESTAMP  

);