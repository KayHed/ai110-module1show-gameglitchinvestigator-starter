# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!


## 📝 Document Your Experience

### Game Purpose

The Impossible Guesser is a number guessing game built
using Python and Streamlit. Players must guess a randomly
generated secret number within a limited number of attempts,
using higher and lower hints to guide their guesses.

### Bugs Identified

- Incorrect higher and lower hints.
- New Game button failed to reset the game status.
- Remaining attempts displayed outdated information.
- Inconsistent integer and string comparisons.
- Incorrect score calculations.
- Incorrect difficulty ranges.
- Invalid inputs consumed attempts.

### Fixes Applied

- Refactored the game logic into logic_utils.py.
- Corrected the higher and lower hint messages.
- Implemented a centralized game reset function.
- Preserved the secret number using session state.
- Updated the attempt counter after processing guesses.
- Corrected scoring and difficulty behavior.
- Added input validation and regression tests.

## 📸 Demo Walkthrough

1. Launch the Streamlit application.
2. Select Easy, Normal, or Hard difficulty.
3. Enter an integer within the displayed range.
4. Press Submit Guess to receive a higher or lower hint.
5. Observe the updated remaining attempts and score.
6. Continue guessing until the correct number is found
   or all attempts are exhausted.
7. Press New Game to reset the game and play again.

## 🧪 Test Results

Paste the final pytest terminal output here.
