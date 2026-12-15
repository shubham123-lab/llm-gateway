SELECT text, model, input_tokens, output_tokens
FROM cache
WHERE  prompt_key = :prompt_key;