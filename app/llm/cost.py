# Example price (asli Gemini price nahi, sirf practice ke liye)
INPUT_PRICE_PER_MILLION = 10      # Rs 10 per 10 lakh input tokens
OUTPUT_PRICE_PER_MILLION = 40     # Rs 40 per 10 lakh output tokens


def calculate_cost(input_tokens, output_tokens):
    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("tokens negative nahi ho sakte")
    cost = (input_tokens * INPUT_PRICE_PER_MILLION
            + output_tokens * OUTPUT_PRICE_PER_MILLION) / 1_000_000
    return round(cost, 6)
