import json
from pathlib import Path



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