"""
game2_definition.py
-------------------
Game 2 – Definition Match (Multiple Choice Quiz)

Rules:
  - The player is shown a word definition.
  - They must choose the correct word from 4 options (A–D).
  - 5 rounds per session.

Scoring:
  - Correct answer on 1st try : 20 pts
  - Wrong answer               : 0 pts for that round
"""

import random
from data import load_words


def _build_choices(correct_entry: dict, all_words: list[dict]) -> list[str]:
    """
    Build a list of 4 word choices: 1 correct + 3 random distractors.
    Returns a shuffled list of 4 word strings.
    """
    correct_word = correct_entry["word"]
    # Collect distractor words (different from the correct word)
    distractors = [w["word"] for w in all_words if w["word"] != correct_word]
    # Randomly pick 3 distractors (or fewer if not enough words)
    distractors = random.sample(distractors, min(3, len(distractors)))
    choices = distractors + [correct_word]
    random.shuffle(choices)
    return choices


def play_definition_match(user: dict, users: list[dict]) -> tuple[int, list[dict]]:
    """
    Run one full session of Definition Match for the given user.
    Returns (total_points_earned, updated_users_list).
    """
    level     = user["level"]
    all_words = load_words(level=level)

    if len(all_words) < 4:
        print("  [!] Not enough words for your current level to run this game.")
        print("      Please change your difficulty level.\n")
        return 0, users

    ROUNDS      = 5
    total_pts   = 0
    correct_cnt = 0

    print("\n" + "=" * 55)
    print("     GAME 2 – DEFINITION MATCH (Multiple Choice)")
    print("=" * 55)
    print(f"  Level  : {level.capitalize()}")
    print(f"  Rounds : {ROUNDS}")
    print("  Read the definition and pick the matching word (A-D).")
    print("-" * 55)

    # Pick ROUNDS unique question words
    questions = random.sample(all_words, min(ROUNDS, len(all_words)))

    for round_num, entry in enumerate(questions, start=1):
        definition   = entry["definition"]
        correct_word = entry["word"]
        subject      = entry["subject"]
        choices      = _build_choices(entry, all_words)

        print(f"\n  Round {round_num} / {ROUNDS}")
        print(f"  Subject    : {subject}")
        print(f"  Definition : {definition}\n")

        # Label choices A, B, C, D
        labels = ["A", "B", "C", "D"]
        for label, choice in zip(labels, choices):
            print(f"    {label}) {choice.capitalize()}")

        # Player input
        while True:
            answer = input("\n  Your answer (A/B/C/D): ").strip().upper()
            if answer in labels:
                break
            print("  [!] Please enter A, B, C, or D.")

        chosen_index = labels.index(answer)
        chosen_word  = choices[chosen_index]

        if chosen_word == correct_word:
            pts = 20
            total_pts   += pts
            correct_cnt += 1
            print(f"  [✓] Correct! +{pts} pts")
        else:
            print(f"  [✗] Wrong! The correct answer was: '{correct_word.capitalize()}'")

        print(f"  Running score : {total_pts} pts")

    # ── Session summary ────────────────────────────────────────────────────────
    print("\n" + "=" * 55)
    print(f"  Session complete!")
    print(f"  Correct answers : {correct_cnt} / {ROUNDS}")
    print(f"  Points earned   : {total_pts}")
    if correct_cnt == ROUNDS:
        print("  🏆 Perfect score! Outstanding!")
    elif correct_cnt >= 3:
        print("  🌟 Great job! Keep it up!")
    else:
        print("  📚 Keep practising – you'll improve!")
    print("=" * 55 + "\n")

    return total_pts, users
