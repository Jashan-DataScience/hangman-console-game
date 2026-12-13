import os
import random

STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """,
]

FALLBACK_WORDS = [
    "python",
    "pantheon",
    "terminal",
    "variable",
    "function",
    "algorithm",
    "keyboard",
    "developer",
]

MAX_MISTAKES = 6


def load_secret_word(filepath="google-10000-english-no-swears.txt", min_len=4, max_len=8):
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            words = [
                line.strip().lower()
                for line in f
                if line.strip().isalpha() and min_len <= len(line.strip()) <= max_len
            ]
        if words:
            return random.choice(words)
    return random.choice(FALLBACK_WORDS)


def format_masked_word(secret_word, correct_guesses):
    return " ".join(ch if ch in correct_guesses else "_" for ch in secret_word)


def play_hangman():
    secret_word = load_secret_word()
    correct_guesses = set()
    guessed_letters = set()
    mistakes = 0

    print("=== Welcome to Hangman ===")

    while mistakes < MAX_MISTAKES:
        print(STAGES[mistakes])
        print("Word:", format_masked_word(secret_word, correct_guesses))
        print(f"Mistakes left: {MAX_MISTAKES - mistakes}")
        print(
            "Guessed letters:",
            ", ".join(sorted(guessed_letters)) if guessed_letters else "None",
        )

        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter (a-z).\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter (no penalty).\n")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            correct_guesses.add(guess)
            print(f"Good job! '{guess}' is in the word.\n")
            if all(ch in correct_guesses for ch in secret_word):
                print("====================================")
                print("Congratulations! You won!")
                print("Secret word:", secret_word)
                print("====================================")
                return
        else:
            mistakes += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    print(STAGES[MAX_MISTAKES])
    print("====================================")
    print("Game Over! You ran out of attempts.")
    print("The secret word was:", secret_word)
    print("====================================")


if __name__ == "__main__":
    play_hangman()