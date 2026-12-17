import logging
import asyncio
from dataclasses import dataclass

from app.llm.cost import calculate_cost
from app.core.retry import retry
from app.core.exceptions import ProviderError, AllProviderFailedError
logger = logging.getLogger(__name__)


@dataclass
class GatewayResult():
    text : str
    model : str
    cost  : float
    from_cache : bool

class Gateway:
    def __init__(self, primary, fallback, cache, log_repo=None, retry_times=3, retry_delay=1):
        self.primary = primary
        self.fallback = fallback
        self.cache = cache
        self.log_repo = log_repo
        self.retry_times = retry_times
        self.retry_delay = retry_delay

    def _call_with_retry(self, provider, prompt):
        safe_generate = retry(times=self.retry_times, delay=self.retry_delay)(provider.generate)
        return safe_generate(prompt)

    def _log(self, app_name, prompt, response, from_cache, cost):
        if self.log_repo is None:
            return
        self.log_repo.add(app_name, prompt, response.model,
                          response.input_tokens, response.output_tokens, from_cache, cost)    

    def ask(self, prompt, app_name="unknown", use_cache=True):
        # 1. Cache check
        if use_cache:
            cached = self.cache.get(prompt)
            if cached is not None:
                logger.info("Cache hit")
                self._log(app_name, prompt, cached, True, 0.0)
                return GatewayResult(cached.text, cached.model, 0.0, True)

        # 2. Pehla model, phir fallback
        try:
            response = self._call_with_retry(self.primary, prompt)
        except ProviderError:
            logger.warning("Primary fail, fallback try kar rahe hain")
            try:
                response = self._call_with_retry(self.fallback, prompt)
            except ProviderError:
                logger.error("Dono providers fail")
                raise AllProviderFailedError("Saare models fail ho gaye")

        # 3. Cost, log, cache
        cost = calculate_cost(response.input_tokens, response.output_tokens)
        logger.info("Jawab mila: model=%s cost=%s", response.model, cost)
        self._log(app_name, prompt, response, False, cost)
        if use_cache:
            self.cache.set(prompt, response)
        return GatewayResult(response.text, response.model, cost, False)

    async def ask_many(self, prompts, app_name="unknown", max_concurrency=3):
        semaphore = asyncio.Semaphore(max_concurrency)

        async def ask_one(prompt):
            async with semaphore:
                return await asyncio.to_thread(self.ask, prompt, app_name)

        return await asyncio.gather(*[ask_one(p) for p in prompts])

    