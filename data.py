"""
data.py
-------
Handles all reading and writing of CSV data files:
  - words.csv  : vocabulary word bank
  - users.csv  : registered user accounts and scores
"""

import csv
import os

# ─── Path helpers ────────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
WORDS_FILE = os.path.join(BASE_DIR, "data", "words.csv")
USERS_FILE = os.path.join(BASE_DIR, "data", "users.csv")


# ─── Word functions ───────────────────────────────────────────────────────────
def load_words(level: str = None, subject: str = None) -> list[dict]:
    """
    Load words from words.csv.
    Optionally filter by 'level' (easy/medium/hard)
    and/or 'subject' (Maths, Science, History, Art, Computer Science).
    Returns a list of dicts with keys: word, definition, subject, level.
    """
    words = []
    with open(WORDS_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Apply filters if provided
            if level and row["level"].lower() != level.lower():
                continue
            if subject and row["subject"].lower() != subject.lower():
                continue
            words.append(row)
    return words


# ─── User functions ───────────────────────────────────────────────────────────
def load_users() -> list[dict]:
    """
    Load all user records from users.csv.
    Returns a list of dicts: username, password, level, total_score.
    """
    users = []
    with open(USERS_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["total_score"] = int(row["total_score"])  # cast to int
            users.append(row)
    return users


def save_users(users: list[dict]) -> None:
    """
    Write all user records back to users.csv.
    """
    fieldnames = ["username", "password", "level", "total_score"]
    with open(USERS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(users)


def update_score(users: list[dict], username: str, points: int) -> list[dict]:
    """
    Add 'points' to the user's total_score in the users list.
    Returns the updated users list (caller should save_users afterwards).
    """
    for user in users:
        if user["username"] == username:
            user["total_score"] += points
            break
    return users


def update_level(users: list[dict], username: str, new_level: str) -> list[dict]:
    """
    Update the difficulty level preference for a user.
    """
    for user in users:
        if user["username"] == username:
            user["level"] = new_level
            break
    return users
