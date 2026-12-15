CREATE TABLE IF NOT EXISTS cache(
    prompt_key     TEXT PRIMARY KEY,
    text           TEXT NOT NULL,
    model          TEXT NOT NULL,
    input_tokens   INTEGER NOT NULL,
    output_tokens  INTEGER NOT NULL,
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP  

);