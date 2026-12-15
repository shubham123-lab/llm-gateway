class GatewayError(Exception):
    """Hamare project ki saari galtiyon ka parent."""

class ProviderError(GatewayError):
    """LLM provider (jaise Gemini) se baat karte waqt galti."""

class RateLimitError(ProviderError):
    """Provider ne 429 diya: limit khatam, thoda ruk ke retry karo."""

class AllProviderFailedError(GatewayError):
    """Saare models try kiye, sab fail ho gaye."""