"""
auth.py
-------
Handles user authentication:
  - register() : create a new user account
  - login()    : verify credentials and return the logged-in user dict
"""

from data import load_users, save_users


# ─── Register ─────────────────────────────────────────────────────────────────
def register(users: list[dict]) -> list[dict]:
    """
    Prompt the user to register a new account.
    Validates that:
      - Username is not empty and not already taken
      - Password is at least 6 characters
    Returns the updated users list.
    """
    print("\n" + "=" * 45)
    print("         REGISTER A NEW ACCOUNT")
    print("=" * 45)

    while True:
        username = input("Enter a username: ").strip()
        if not username:
            print("  [!] Username cannot be empty. Try again.")
            continue
        # Check if username already exists (case-insensitive)
        existing = [u["username"].lower() for u in users]
        if username.lower() in existing:
            print("  [!] That username is already taken. Try another.")
            continue
        break

    while True:
        password = input("Enter a password (min 6 characters): ").strip()
        if len(password) < 6:
            print("  [!] Password too short. Please use at least 6 characters.")
            continue
        confirm = input("Confirm your password: ").strip()
        if password != confirm:
            print("  [!] Passwords do not match. Please try again.")
            continue
        break

    # Default difficulty level for new users is 'easy'
    new_user = {
        "username":    username,
        "password":    password,
        "level":       "easy",
        "total_score": 0,
    }
    users.append(new_user)
    save_users(users)

    print(f"\n  [✓] Account '{username}' created successfully!")
    print("      Your default difficulty level is: easy")
    print("      You can change this from the main menu.\n")
    return users


# ─── Login ─────────────────────────────────────────────────────────────────────
def login(users: list[dict]) -> dict | None:
    """
    Prompt the user to log in.
    Returns the matching user dict on success, or None on failure.
    Allows 3 attempts before returning None.
    """
    print("\n" + "=" * 45)
    print("              LOGIN")
    print("=" * 45)

    max_attempts = 3
    for attempt in range(1, max_attempts + 1):
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        for user in users:
            if (user["username"].lower() == username.lower()
                    and user["password"] == password):
                print(f"\n  [✓] Welcome back, {user['username']}!")
                print(f"      Current level : {user['level'].capitalize()}")
                print(f"      Total score   : {user['total_score']} pts\n")
                return user

        remaining = max_attempts - attempt
        if remaining > 0:
            print(f"  [✗] Invalid username or password. "
                  f"{remaining} attempt(s) remaining.\n")
        else:
            print("  [✗] Too many failed attempts. Returning to previous menu.\n")

    return None
