from google import genai
from google.genai import errors

from app.core.exceptions import ProviderError, RateLimitError
from app.llm.providers.base import LLMProvider, LLMResponse


from google import genai
from google.genai import errors

from app.core.exceptions import ProviderError, RateLimitError
from app.llm.providers.base import LLMProvider, LLMResponse


class GeminiProvider(LLMProvider):

    def __init__(self, api_key, model):
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate(self, prompt: str) -> LLMResponse:
        try:
            response = self.client.models.generate_content(model=self.model, contents=prompt)
        except errors.APIError as e:
            if e.code == 429:
                raise RateLimitError(f"{self.model}: 429 rate limit") from e
            raise ProviderError(f"{self.model}: API error {e.code}") from e
        except Exception as e:
            raise ProviderError(f"{self.model}: {e}") from e

        usage = response.usage_metadata
        return LLMResponse(
            text=response.text or "",
            input_tokens=usage.prompt_token_count or 0,
            output_tokens=(usage.candidates_token_count or 0) + (usage.thoughts_token_count or 0),
            model=self.model,
        )