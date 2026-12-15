CREATE TABLE IF NOT EXISTS request_logs (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    app_name       TEXT    NOT NULL,
    prompt         TEXT    NOT NULL,
    model          TEXT    NOT NULL,
    input_tokens   INTEGER NOT NULL,
    output_tokens  INTEGER NOT NULL,
    from_cache     BOOLEAN NOT NULL,
    cost           REAL    NOT NULL,
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);