
import random
import streamlit as st

from logic_utils import (
    get_range_for_difficulty,
    parse_guess,
    check_guess,
    update_score
)

st.set_page_config(
    page_title="Glitchy Guesser",
    page_icon="🎮"
)

st.title("🎮 Game Glitch Investigator")
st.caption("Test your luck and guess the secret number!")

st.sidebar.header("Settings")

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Easy", "Normal", "Hard"],
    index=1,
)

attempt_limit_map = {
    "Easy": 6,
    "Normal": 8,
    "Hard": 5,
}

attempt_limit = attempt_limit_map[difficulty]
low, high = get_range_for_difficulty(difficulty)

st.sidebar.caption(f"Range: {low} to {high}")
st.sidebar.caption(f"Attempts allowed: {attempt_limit}")


def reset_game():
    """Reset all game-related session state variables."""
    st.session_state.secret = random.randint(low, high)
    st.session_state.attempts = 0
    st.session_state.score = 0
    st.session_state.status = "playing"
    st.session_state.history = []
    st.session_state.difficulty = difficulty
    st.session_state.message = ""


# Fixed: Initialize attempts at zero and preserve game state.
if "secret" not in st.session_state:
    reset_game()

# Reset the game when the difficulty changes.
if st.session_state.difficulty != difficulty:
    reset_game()

st.subheader("Make a guess")

game_info = st.empty()

raw_guess = st.text_input(
    "Enter your guess:",
    key=f"guess_input_{difficulty}"
)

col1, col2, col3 = st.columns(3)

with col1:
    submit = st.button("Submit Guess 🚀")

with col2:
    new_game = st.button("New Game 🔁")

with col3:
    show_hint = st.checkbox("Show hint", value=True)


# Fixed: Reset all session state variables.
if new_game:
    reset_game()
    st.success("New game started.")


if submit and not new_game:
    if st.session_state.status != "playing":
        st.error("Game over. Start a new game to try again.")

    else:
        ok, guess_int, err = parse_guess(raw_guess)

        if not ok:
            st.error(err)

        elif not low <= guess_int <= high:
            st.error(f"Enter a number between {low} and {high}.")

        else:
            st.session_state.attempts += 1
            st.session_state.history.append(guess_int)

            # Fixed: Compare integers instead of strings.
            outcome = check_guess(
                guess_int,
                st.session_state.secret
            )

            # Fixed: Provide the correct hint direction.
            hints = {
                "Win": "🎉 Correct!",
                "Too High": "📉 Go LOWER!",
                "Too Low": "📈 Go HIGHER!"
            }

            st.session_state.message = hints[outcome]

            st.session_state.score = update_score(
                current_score=st.session_state.score,
                outcome=outcome,
                attempt_number=st.session_state.attempts
            )

            if outcome == "Win":
                st.session_state.status = "won"
                st.balloons()

            elif st.session_state.attempts >= attempt_limit:
                st.session_state.status = "lost"


if st.session_state.status == "won":
    st.success(
        f"You won! The secret was {st.session_state.secret}. "
        f"Final score: {st.session_state.score}"
    )

elif st.session_state.status == "lost":
    st.error(
        f"Out of attempts! "
        f"The secret was {st.session_state.secret}. "
        f"Score: {st.session_state.score}"
    )

elif show_hint and st.session_state.message:
    st.warning(st.session_state.message)


# Fixed: Display the counter after processing the guess.
game_info.info(
    f"Guess a number between {low} and {high}. "
    f"Attempts left: "
    f"{attempt_limit - st.session_state.attempts}"
)


with st.expander("Developer Debug Info"):
    st.write("Secret:", st.session_state.secret)
    st.write("Attempts:", st.session_state.attempts)
    st.write("Score:", st.session_state.score)
    st.write("Difficulty:", difficulty)
    st.write("History:", st.session_state.history)


st.divider()
st.caption("Built with AI, debugged and verified by a human.")
