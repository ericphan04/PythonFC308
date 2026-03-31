"""
main.py
-------
Vocabulary Builder – Entry Point
FC308 Programming Assignment Part 2

Author  : [Your Name]
Date    : 2026

Description:
    A console-based vocabulary learning program for students.
    Supports login/registration, two word games (Hangman and
    Definition Match), a leaderboard, and difficulty settings.
    All user progress is persisted to CSV files.

Structure:
    main.py            – Main menu and program flow
    auth.py            – Login / Register
    data.py            – CSV read/write utilities
    game1_hangman.py   – Game 1: Hangman
    game2_definition.py– Game 2: Definition Match
    highscore.py       – Leaderboard display
    data/users.csv     – User accounts and scores
    data/words.csv     – Vocabulary word bank
"""

import os
import sys

# Add the program's folder to the Python path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data              import load_users, save_users, update_score, update_level
from auth              import login, register
from game1_hangman     import play_hangman
from game2_definition  import play_definition_match
from highscore         import show_leaderboard


# ─── Banner ───────────────────────────────────────────────────────────────────
BANNER = r"""
  ╔══════════════════════════════════════════════════╗
  ║                                                  ║
  ║     📚  VOCABULARY BUILDER  📚                   ║
  ║     Improve your words, improve your world!      ║
  ║                                                  ║
  ╚══════════════════════════════════════════════════╝
"""

SUBJECTS = [
    "Maths",
    "Science",
    "History",
    "Art",
    "Computer Science",
    "All subjects",
]

LEVELS = ["easy", "medium", "hard"]


# ─── Helper: clear screen ─────────────────────────────────────────────────────
def clear_screen() -> None:
    """Clear the terminal screen (works on Windows and Unix)."""
    os.system("cls" if os.name == "nt" else "clear")


# ─── Auth menu (before login) ─────────────────────────────────────────────────
def auth_menu(users: list[dict]) -> tuple[dict | None, list[dict]]:
    """
    Display the welcome / auth menu.
    Returns (logged_in_user_dict, updated_users) or (None, users) on exit.
    """
    while True:
        print(BANNER)
        print("  ─── Main Menu ───────────────────────────────")
        print("    1. Login")
        print("    2. Register a new account")
        print("    3. View Leaderboard")
        print("    4. Exit")
        print("  ─────────────────────────────────────────────")

        choice = input("  Select an option (1-4): ").strip()

        if choice == "1":
            user = login(users)
            if user:
                return user, users
            # login failed (too many attempts) – loop back
        elif choice == "2":
            users = register(users)
        elif choice == "3":
            show_leaderboard(users)
            input("  Press ENTER to return to the menu...")
        elif choice == "4":
            print("\n  Thank you for using Vocabulary Builder. Goodbye! 👋\n")
            sys.exit(0)
        else:
            print("  [!] Invalid option. Please choose 1–4.\n")


# ─── Change difficulty level ──────────────────────────────────────────────────
def change_level_menu(user: dict, users: list[dict]) -> tuple[dict, list[dict]]:
    """Let the player choose a new difficulty level."""
    print("\n  ─── Change Difficulty Level ───")
    for i, lvl in enumerate(LEVELS, 1):
        marker = " ◀ current" if lvl == user["level"] else ""
        print(f"    {i}. {lvl.capitalize()}{marker}")
    print("    4. Cancel")

    while True:
        choice = input("  Select a level (1-4): ").strip()
        if choice in ("1", "2", "3"):
            new_level       = LEVELS[int(choice) - 1]
            users           = update_level(users, user["username"], new_level)
            save_users(users)
            # Update the live user dict
            user["level"]   = new_level
            print(f"  [✓] Difficulty changed to: {new_level.capitalize()}\n")
            return user, users
        elif choice == "4":
            print("  [!] Level unchanged.\n")
            return user, users
        else:
            print("  [!] Please enter 1, 2, 3, or 4.")


# ─── Game menu (after login) ──────────────────────────────────────────────────
def game_menu(user: dict, users: list[dict]) -> list[dict]:
    """
    Display the in-game menu for a logged-in user.
    Handles game selection, leaderboard, level change, and logout.
    Returns the final updated users list.
    """
    while True:
        print("\n" + "=" * 50)
        print(f"  Hello, {user['username']}! 👋")
        print(f"  Level : {user['level'].capitalize()}  |  "
              f"Total Score : {user['total_score']} pts")
        print("=" * 50)
        print("  ─── Game Menu ───────────────────────────────")
        print("    1. Game 1 – Hangman (Word Guessing)")
        print("    2. Game 2 – Definition Match (MCQ)")
        print("    3. View Leaderboard")
        print("    4. Change Difficulty Level")
        print("    5. Logout")
        print("  ─────────────────────────────────────────────")

        choice = input("  Select an option (1-5): ").strip()

        # ── Game 1: Hangman ───────────────────────────────────────────────────
        if choice == "1":
            points, users = play_hangman(user, users)
            if points > 0:
                users = update_score(users, user["username"], points)
                save_users(users)
                # Sync the live user dict
                user["total_score"] += points
                print(f"  [✓] {points} pts added to your account!")
                print(f"      New total: {user['total_score']} pts\n")
            input("  Press ENTER to return to the menu...")

        # ── Game 2: Definition Match ──────────────────────────────────────────
        elif choice == "2":
            points, users = play_definition_match(user, users)
            if points > 0:
                users = update_score(users, user["username"], points)
                save_users(users)
                user["total_score"] += points
                print(f"  [✓] {points} pts added to your account!")
                print(f"      New total: {user['total_score']} pts\n")
            input("  Press ENTER to return to the menu...")

        # ── Leaderboard ───────────────────────────────────────────────────────
        elif choice == "3":
            show_leaderboard(users)
            input("  Press ENTER to return to the menu...")

        # ── Change level ──────────────────────────────────────────────────────
        elif choice == "4":
            user, users = change_level_menu(user, users)

        # ── Logout ────────────────────────────────────────────────────────────
        elif choice == "5":
            print(f"\n  Logging out '{user['username']}'... "
                  f"Final score: {user['total_score']} pts. Goodbye! 👋\n")
            return users

        else:
            print("  [!] Invalid option. Please choose 1–5.\n")


# ─── Program entry point ──────────────────────────────────────────────────────
def main() -> None:
    """Main program loop: load data → auth → game → repeat."""
    users = load_users()

    while True:
        # Auth menu: login or register
        user, users = auth_menu(users)
        if user is None:
            break  # Should not reach here (auth_menu exits on '4')

        # Game menu for logged-in user
        users = game_menu(user, users)
        # After logout, loop back to the auth menu


if __name__ == "__main__":
    main()
