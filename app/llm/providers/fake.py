from app.llm.providers.base import LLMProvider, LLMResponse


class FakeProvider(LLMProvider):
    def generate(self, prompt: str) -> LLMResponse:
        words= len(prompt.split())
        return LLMResponse(
            text = "Fake jawab: " + prompt,
            input_tokens=words,
            output_tokens= 5,
            model= "fake-model"
        )

