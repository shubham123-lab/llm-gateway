from pydantic import BaseModel, Field, ConfigDict
from typing import Annotated


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    app_name: str = Field(min_length=1, max_length=50)
    prompt: str = Field(min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    text: str
    model: str
    cost: float
    from_cache: bool


class AppStats(BaseModel):
    app_name: str
    total_requests: int
    cache_hits: int
    total_cost: float

class BatchRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    app_name: str = Field(min_length=1, max_length=50)
    prompts: list[Annotated[str, Field(min_length=1, max_length=4000)]] = Field(min_length=1, max_length=20)


class BatchResponse(BaseModel):
    results: list[ChatResponse]