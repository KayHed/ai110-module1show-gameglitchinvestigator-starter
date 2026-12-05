# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

When I first ran the game, the interface appeared to work properly, but I noticed several issues while playing. The first bug was that the hints provided incorrect directions, making it difficult to guess the secret number. The second bug was that the New Game button reset the remaining attempts but did not allow me to start playing again. I also noticed that the game displayed one remaining attempt even though it had already indicated that I was out of attempts.

**Bug Reproduction Log**

| Input | Expected Behavior | Actual Behavior | Console Output / Error |
|-------|-------------------|-----------------|------------------------|
| Enter a guess of 1 when the secret number is 86. | The game should display "Go HIGHER!" | The game displays "Go LOWER!" | UI: Go LOWER! |
| Click New Game after losing and submit a guess of 13. | The game should reset and accept new guesses. | The attempts reset to 8, but the game prevents the player from guessing again. | UI: Game over. Start a new game to try again. |
| Submit an incorrect guess with one remaining attempt. | The remaining attempts should decrease to 0 and the game should end. | The game ends, but the remaining attempts indicator still displays 1. | UI: Out of attempts! The secret was 86. Score: -35 |

---

## 2. How did you use AI as a teammate?

I used ChatGPT to investigate bugs, understand their causes,
and suggest improvements to the game. One correct suggestion
was to reset all game-related session state variables when
the New Game button was pressed. An AI suggestion that I did
not accept as originally written was returning both the
outcome and hint message from check_guess(), because the
provided tests expected only a string. We modified the
function to return only the outcome and verified the change
using pytest.

---

## 3. Debugging and testing your fixes

I used automated testing and manual gameplay to determine
whether the bugs were fixed. I ran the three original pytest
tests, and all three passed successfully. ChatGPT also helped
me develop eight additional tests covering input validation,
scoring, difficulty ranges, and numerical type consistency.
These tests helped me evaluate individual functions without
having to launch the entire Streamlit application.

---

## 4. What did you learn about Streamlit and state?

I learned that Streamlit reruns the Python script whenever
a user interacts with a widget, such as pressing a button.
Regular variables may be recreated during these reruns.
Session state allows information such as the secret number,
score, and remaining attempts to persist between interactions.
When starting a new game, the relevant session state variables
must be reset to prevent information from the previous game
from affecting the new one.

---

## 5. Looking ahead: your developer habits

One habit I want to reuse is documenting bugs before modifying
the source code and creating automated tests to verify my
solutions. Next time I work with AI, I will provide the
existing test requirements before asking it to generate code.
This project taught me that AI-generated code can appear
functional while still containing logical errors. AI is a
valuable development tool, but its suggestions should always
be reviewed and tested.
