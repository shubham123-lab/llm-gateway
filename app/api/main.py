from fastapi import FastAPI, HTTPException

from app.api.schemas import ChatRequest, ChatResponse, AppStats, BatchRequest, BatchResponse
from app.core.exceptions import AllProviderFailedError
from app.core.logging_config import setup_logging
from app.db.connection import Database
from app.db.cache_repo import DbCache
from app.db.request_log_repo import RequestLogRepo
from app.llm.gateway import Gateway
from app.llm.providers.fake import FakeProvider
from app.core.config import settings
from app.llm.providers.gemini import GeminiProvider


def create_app(db_url=None, primary=None, fallback=None, retry_delay=None):
    setup_logging()

    db = Database(db_url or settings.db_url)
    db.create_tables()
    log_repo = RequestLogRepo(db)
    primary = primary or GeminiProvider(settings.gemini_api_key, settings.primary_model)
    fallback = fallback or GeminiProvider(settings.gemini_api_key, settings.fallback_model)
    gateway = Gateway(primary, fallback, DbCache(db), log_repo=log_repo,
                      retry_times=settings.retry_times,
                      retry_delay=settings.retry_delay if retry_delay is None else retry_delay)
    
    app = FastAPI(title="LLM Gateway")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/chat", response_model=ChatResponse)
    def chat(req: ChatRequest):
        try:
            result = gateway.ask(req.prompt, app_name=req.app_name)
        except AllProviderFailedError:
            raise HTTPException(status_code=503, detail="Saare models abhi fail hain, thodi der baad try karein")
        return ChatResponse(
            text=result.text,
            model=result.model,
            cost=result.cost,
            from_cache=result.from_cache,
        )
    
    @app.post("/batch", response_model=BatchResponse)
    async def batch(req: BatchRequest):
        try:
            results = await gateway.ask_many(req.prompts, app_name=req.app_name,
                                             max_concurrency=settings.max_concurrency)
        except AllProviderFailedError:
            raise HTTPException(status_code=503, detail="Saare models abhi fail hain, thodi der baad try karein")
        return BatchResponse(results=[
            ChatResponse(text=r.text, model=r.model, cost=r.cost, from_cache=r.from_cache)
            for r in results
        ])

    
    @app.get("/stats", response_model=list[AppStats])
    def stats():
        return log_repo.stats()

    return app


app = create_app()