from logic_utils import check_guess

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    result = check_guess(50, 50)
    assert result == "Win"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    result = check_guess(60, 50)
    assert result == "Too High"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    result = check_guess(40, 50)
    assert result == "Too Low"


from logic_utils import (
    parse_guess,
    update_score,
    get_range_for_difficulty
)


def test_empty_guess():
    ok, guess, error = parse_guess("")
    assert ok is False
    assert guess is None


def test_invalid_guess():
    ok, guess, error = parse_guess("hello")
    assert ok is False


def test_decimal_guess():
    ok, guess, error = parse_guess("5.5")
    assert ok is False


def test_valid_guess():
    ok, guess, error = parse_guess("50")
    assert ok is True
    assert guess == 50
    assert error is None


def test_string_secret():
    assert check_guess(50, "50") == "Win"


def test_incorrect_guess_score():
    assert update_score(0, "Too High", 2) == -5
    assert update_score(0, "Too Low", 2) == -5


def test_winning_score():
    assert update_score(0, "Win", 1) == 90


def test_difficulty_ranges():
    assert get_range_for_difficulty("Easy") == (1, 20)
    assert get_range_for_difficulty("Normal") == (1, 100)
    assert get_range_for_difficulty("Hard") == (1, 200)
