# Number Guessing Game

A simple command-line game built in Python. The computer picks a secret number between 1 and 10, and you try to guess it. After each guess the game tells you whether you were too high or too low, counts your attempts, and lets you play again. Built as a hands-on project to practice Python fundamentals and the Git/GitHub workflow.

## How to run

You'll need Python 3 installed. Then, from the project folder:
python main.py

## How to play

The game asks you to guess a number between 1 and 10. Type a number and press Enter. It will tell you if your guess was **too low** or **too high**, and you keep guessing until you get it right. When you win, it shows how many tries it took. Then you can type `y` to play another round, or anything else to quit.

## How it was built

The project was built feature by feature, each on its own branch and merged through a pull request:

- Generate a random secret number and take a single guess
- Loop so the player can keep guessing until correct
- Give "too high" / "too low" hints after each guess
- Count the number of attempts and report it on a win
- Wrap the game in a function so the player can play again

## What I learned

**Python**

- Using `while True` loops with `break` to control when a loop ends
- `if` / `elif` / `else` for branching logic (correct vs. too high vs. too low)
- Writing and calling functions, and using a `main()` entry point
- Reading user input and converting it with `int()`
- Formatting output with f-strings
- The `random` module for generating a secret number

**Git & GitHub**

- The core workflow: `add` → `commit` → `push`
- Creating feature branches with `git switch -c` and keeping `main` clean
- Opening pull requests, reading the diff, and merging
- Pulling merged changes back down to my local `main`
- Resolving a merge conflict by hand
- Using `git stash` to shelve work-in-progress while switching branches

## Possible next steps

- Guard against invalid input (e.g. letters) with `try`/`except`
- Let the player choose the number range at the start
- Track the best score (fewest guesses) across rounds