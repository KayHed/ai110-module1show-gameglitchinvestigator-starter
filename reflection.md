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

- Which AI tools did you use on this project (for example: ChatGPT, Gemini, Copilot)?
- Give one example of an AI suggestion that was correct (including what the AI suggested and how you verified the result).
- Give one example of an AI suggestion you did not accept as written (including what the AI suggested, why you rejected or changed it, and how you verified your version). It does not have to be a suggestion that was wrong: over-engineered, out of scope, harder to read, or a poor fit for this codebase all count.

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed?
- Describe at least one test you ran (manual or using pytest)  
  and what it showed you about your code.
- Did AI help you design or understand any tests? How?

---

## 4. What did you learn about Streamlit and state?

- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
  - This could be a testing habit, a prompting strategy, or a way you used Git.
- What is one thing you would do differently next time you work with AI on a coding task?
- In one or two sentences, describe how this project changed the way you think about AI generated code.
