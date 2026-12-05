
def get_range_for_difficulty(difficulty: str):
    """Return the inclusive range for a given difficulty."""
    if difficulty == "Easy":
        return 1, 20
    if difficulty == "Normal":
        return 1, 100
    if difficulty == "Hard":
        return 1, 200

    return 1, 100


def parse_guess(raw: str):
    """Convert user input into an integer guess."""
    if raw is None or not raw.strip():
        return False, None, "Enter a guess."

    try:
        value = int(raw)
    except ValueError:
        return False, None, "That is not a number."

    return True, value, None


def check_guess(guess, secret):
    """Compare the guess with the secret number."""
    guess = int(guess)
    secret = int(secret)

    if guess == secret:
        return "Win"

    if guess > secret:
        return "Too High"

    return "Too Low"


def update_score(current_score: int, outcome: str,
                 attempt_number: int):
    """Update the player's score based on the guess."""
    if outcome == "Win":
        points = max(10, 100 - 10 * attempt_number)
        return current_score + points

    if outcome in ("Too High", "Too Low"):
        return current_score - 5

    return current_score
