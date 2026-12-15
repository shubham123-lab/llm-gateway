INSERT INTO cache (
    prompt_key,
    text,
    model,
    input_tokens,
    output_tokens)
VALUES (
    :prompt_key,
    :text,
    :model,
    :input_tokens,
    :output_tokens)
ON CONFLICT (prompt_key) DO NOTHING;