import json
from pathlib import Path

from app.core.config import settings
from app.core.logging_config import setup_logging
from app.db.cache_repo import DbCache
from app.db.connection import Database
from app.db.eval_run_repo import EvalRunRepo
from app.db.request_log_repo import RequestLogRepo
from app.llm.gateway import Gateway
from app.llm.providers.gemini import GeminiProvider



QUESTIONS_FILE = Path(__file__).parent / "questions.json"

def load_questions():
    with open(QUESTIONS_FILE) as f:
        return json.load(f)
    

def is_correct(answer, expected):
    answer= answer.strip().lower()
    passed = any(word in answer for word in expected) 
    return passed 

def run_eval(gateway, questions):
    passed = 0

    for q in questions:
        result = gateway.ask(q["question"], app_name="eval", use_cache=False)
        ok = is_correct(result.text, q["expected"])

        if ok:
            passed += 1

        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] Q{q['id']}: {result.text.strip()[:60]}")

    return passed

def main():
    setup_logging(settings.log_level)

    # 1. DB taiyaar
    db = Database(settings.db_url)
    db.create_tables()

    # 2. Gateway banao, bilkul create_app() jaisa, asli Gemini ke saath
    gateway = Gateway(
        GeminiProvider(settings.gemini_api_key, settings.primary_model),
        GeminiProvider(settings.gemini_api_key, settings.fallback_model),
        DbCache(db),
        log_repo=RequestLogRepo(db),
        retry_times=settings.retry_times,
        retry_delay=settings.retry_delay,
    )

    # 3. Eval chalao
    questions = load_questions()
    total = len(questions)
    passed = run_eval(gateway, questions)
    pass_rate = round(passed / total * 100, 1)

    # 4. Result dikhao aur DB mein save karo
    print(f"\nModel: {settings.primary_model}")
    print(f"Result: {passed}/{total} passed ({pass_rate}%)")
    EvalRunRepo(db).add(settings.primary_model, total, passed, pass_rate)


if __name__ == "__main__":
    main()