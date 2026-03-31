"""
highscore.py
------------
Displays the Leaderboard (top 10 users by total_score).
"""


def show_leaderboard(users: list[dict]) -> None:
    """
    Print the top 10 users sorted by total_score in descending order.
    """
    print("\n" + "=" * 50)
    print("           🏆  LEADERBOARD – TOP 10  🏆")
    print("=" * 50)
    print(f"  {'Rank':<6} {'Username':<20} {'Level':<10} {'Score'}")
    print("-" * 50)

    # Sort users by total_score highest first
    sorted_users = sorted(users, key=lambda u: u["total_score"], reverse=True)
    top_10 = sorted_users[:10]

    if not top_10:
        print("  No scores recorded yet.")
    else:
        for rank, user in enumerate(top_10, start=1):
            medal = ""
            if rank == 1:
                medal = "🥇"
            elif rank == 2:
                medal = "🥈"
            elif rank == 3:
                medal = "🥉"
            print(
                f"  {rank:<6} {user['username']:<20} "
                f"{user['level'].capitalize():<10} {user['total_score']} pts {medal}"
            )

    print("=" * 50 + "\n")
