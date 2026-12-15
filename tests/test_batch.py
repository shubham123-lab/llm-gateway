import asyncio
import time

from app.llm.cache import Cache
from app.llm.gateway import Gateway
from app.llm.providers.base import LLMProvider, LLMResponse


class SlowFakeProvider(LLMProvider):
    def generate(self, prompt):
        time.sleep(0.2)                      # jaise Gemini ka wait
        return LLMResponse("Fake jawab: " + prompt, 1, 5, "slow-fake")


def test_ask_many_runs_concurrently():
    gw = Gateway(SlowFakeProvider(), SlowFakeProvider(), Cache(), retry_delay=0)
    prompts = [f"sawaal {i}" for i in range(5)]

    start = time.time()
    results = asyncio.run(gw.ask_many(prompts, max_concurrency=5))
    took = time.time() - start

    assert [r.text for r in results] == [f"Fake jawab: sawaal {i}" for i in range(5)]
    assert took < 0.6                        # ek ke baad ek hota toh ~1.0 sec


def test_semaphore_limits_concurrency():
    gw = Gateway(SlowFakeProvider(), SlowFakeProvider(), Cache(), retry_delay=0)
    prompts = [f"sawaal {i}" for i in range(4)]

    start = time.time()
    asyncio.run(gw.ask_many(prompts, max_concurrency=2))
    took = time.time() - start

    assert 0.35 < took < 0.7                 # 2-2 ki do lehar = ~0.4 sec