from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass
class LLMResponse:
    text : str
    input_tokens : int
    output_tokens : int
    model : str


class LLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> LLMResponse:
        """Har provider ko yeh method banana hi padega."""