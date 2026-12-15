INSERT INTO request_logs (
    app_name, 
    prompt, 
    model, 
    input_tokens, 
    output_tokens, 
    from_cache, 
    cost)
VALUES (
    :app_name, 
    :prompt, 
    :model, 
    :input_tokens, 
    :output_tokens,
    :from_cache, 
    :cost);