from evals.run_eval import is_correct


def test_correct_answer_with_capital_letters():
    assert is_correct("The capital is Paris.", ["paris"]) is True


def test_any_expected_word_is_enough():
    assert is_correct("It is four.", ["4", "four"]) is True


def test_wrong_answer():
    assert is_correct("I don't know", ["paris"]) is False


def test_known_weakness_negation():
    # Keyword check ki kamzori: galat jawab bhi pass ho jaata hai
    assert is_correct("It is not Paris.", ["paris"]) is True