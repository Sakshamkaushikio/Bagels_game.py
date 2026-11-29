# 🎮 Bagels – Number Guessing Game

A command-line number guessing game built using Python. The computer randomly generates a three-digit number, and the player has 10 attempts to guess it correctly.

The game provides clues using three responses: **Pico, Fermi, and Bagels**.

## 🎯 Game Rules

The computer generates a random three-digit number.

The player gets 10 guesses to figure out the secret number.

| Clue | Meaning |
|---|---|
| **Pico** | One or more digits are correct but in the wrong position. |
| **Fermi** | At least one digit is correct and in the right position. |
| **Bagels** | None of the guessed digits are correct. |

**Example:**

Suppose the secret number is `123`.

- Guess: `456` → Bagels
- Guess: `456` → Bagels
- Guess: `321` → Fermi (the digit 1 is in the correct position)
- Guess: `312` → Pico (correct digits, but all in the wrong positions)
- Guess: `123` → You win!

## ✨ Features

- Random three-digit number generation.
- 10 attempts per game.
- Pico, Fermi, and Bagels feedback system.
- Input length validation.
- Automatic win and loss detection.
- Option to replay without restarting the program.
- Separate functions for game logic and program control.

## 🛠️ Technologies Used

- Python 3
- `random` module
- Built-in functions: `input()`, `print()`, `zip()`
- String methods: `strip()`, `casefold()`
- Conditional statements and loops
- User-defined functions

## 🚀 How to Run

**1. Clone the repository**

```bash
git clone <your-repository-url>
```

**2. Navigate to the project directory**

```bash
cd Bagels
```

**3. Run the Python file**

```bash
python bagels.py
```

## 📚 Concepts Practised

This project helped me practise:

- Writing and calling functions.
- Using `while` loops for repeated execution.
- Implementing conditional logic using `if`, `elif`, and `else`.
- Working with strings and indexing.
- Using `zip()` to iterate over two lists simultaneously.
- Generating random numbers.
- Validating user input.
- Managing attempts using counters.
- Organising a program into reusable functions.

## 🔮 Future Improvements

- Prevent repeated digits in the secret number.
- Improve input validation.
- Provide more precise clues when multiple digits match.
- Add difficulty levels.
- Track the player's best score.

---

**Author:** Saksham

*Built as a Python practice project to strengthen programming fundamentals and problem-solving skills.*