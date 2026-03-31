"""
game1_hangman.py
----------------
Game 1 – Hangman (Word Guessing Game)

Rules:
  - A random word is selected based on the player's difficulty level.
  - The player guesses one letter at a time.
  - Up to 6 wrong guesses are allowed (classic Hangman).
  - Correctly guessed letters are revealed in the word.
  - The player may also attempt to guess the full word at any time.

Scoring:
  - Win  : 10 pts base  –  number of wrong guesses
  - Lose : 0 pts
"""

import random
from data import load_words


# ─── ASCII art stages (0 wrong = safe, 6 wrong = full hangman) ───────────────
HANGMAN_STAGES = [
    # 0 wrong guesses
    """
       +---+
           |
           |
           |
           |
           |
    =========""",
    # 1
    """
       +---+
       O   |
           |
           |
           |
           |
    =========""",
    # 2
    """
       +---+
       O   |
       |   |
           |
           |
           |
    =========""",
    # 3
    """
       +---+
       O   |
      /|   |
           |
           |
           |
    =========""",
    # 4
    """
       +---+
       O   |
      /|\\  |
           |
           |
           |
    =========""",
    # 5
    """
       +---+
       O   |
      /|\\  |
      /    |
           |
           |
    =========""",
    # 6 wrong – game over
    """
       +---+
       O   |
      /|\\  |
      / \\  |
           |
           |
    ========="""
]
MAX_WRONG = 6


def _display_state(word: str, guessed_letters: set, wrong_count: int) -> None:
    """Print the current hangman figure and the word with blanks."""
    print(HANGMAN_STAGES[wrong_count])
    # Build display: show letter if guessed, else underscore
    display = " ".join(c if c in guessed_letters else "_" for c in word)
    print(f"\n  Word : {display}")
    print(f"  Guessed letters : {', '.join(sorted(guessed_letters)) or 'None'}")
    print(f"  Wrong guesses left : {MAX_WRONG - wrong_count}\n")


def play_hangman(user: dict, users: list[dict]) -> tuple[int, list[dict]]:
    """
    Run one full round of Hangman for the given user.
    Returns (points_earned, updated_users_list).
    """
    level = user["level"]
    words = load_words(level=level)

    if not words:
        print("  [!] No words found for your current level. Please change your level.")
        return 0, users

    # Pick a random word entry
    entry      = random.choice(words)
    word       = entry["word"].lower()
    definition = entry["definition"]
    subject    = entry["subject"]

    guessed_letters: set = set()
    wrong_count = 0
    won = False

    print("\n" + "=" * 50)
    print("       GAME 1 – HANGMAN (Word Guessing)")
    print("=" * 50)
    print(f"  Subject  : {subject}")
    print(f"  Level    : {level.capitalize()}")
    print(f"  Hint     : {definition}")
    print(f"  Letters  : {len(word)}")
    print("\n  Type a single letter to guess, or type")
    print("  the full word to attempt a direct guess.")
    print("  Type '?' to see the hint again.")
    print("-" * 50)

    while wrong_count < MAX_WRONG:
        _display_state(word, guessed_letters, wrong_count)

        guess = input("  Your guess: ").strip().lower()

        # Show hint again
        if guess == "?":
            print(f"\n  Hint: {definition}\n")
            continue

        # Empty input
        if not guess:
            print("  [!] Please enter a letter or the full word.\n")
            continue

        # ── Full word guess ────────────────────────────────────────────────
        if len(guess) > 1:
            if guess == word:
                guessed_letters.update(word)   # reveal all letters
                won = True
                break
            else:
                print(f"  [✗] '{guess}' is not the right word!\n")
                wrong_count += 1
                continue

        # ── Single letter guess ────────────────────────────────────────────
        if not guess.isalpha():
            print("  [!] Please enter a valid letter.\n")
            continue

        if guess in guessed_letters:
            print(f"  [!] You already guessed '{guess}'. Try a different one.\n")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print(f"  [✓] '{guess}' is in the word!\n")
            # Check if all letters are revealed
            if all(c in guessed_letters for c in word):
                won = True
                break
        else:
            print(f"  [✗] '{guess}' is NOT in the word.\n")
            wrong_count += 1

    # ── Game over ─────────────────────────────────────────────────────────────
    print("\n" + "=" * 50)
    if won:
        points = max(10 - wrong_count, 1)   # minimum 1 pt
        print(f"  🎉 WELL DONE! You guessed the word: '{word.upper()}'")
        print(f"  Points earned this round : {points}")
    else:
        points = 0
        print(HANGMAN_STAGES[MAX_WRONG])
        print(f"  😔 GAME OVER! The word was: '{word.upper()}'")
        print("  Better luck next time!")

    print("=" * 50 + "\n")

    return points, users
