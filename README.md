# Vocabulary Builder

A console-based vocabulary learning application built in Python for FC308 Programming Assignment Part 2.

## Features
- 🔐 Login & Register with validation
- 🎮 Game 1: **Hangman** – guess letters with ASCII art
- 🎮 Game 2: **Definition Match** – 5-round multiple choice quiz
- 📊 Score tracking saved to CSV
- 🏆 Leaderboard (top 10)
- ⚙️ 3 difficulty levels: Easy / Medium / Hard
- 📚 45 words across 5 subjects (Maths, Science, History, Art, Computer Science)

## How to Run

```bash
cd vocabulary_builder
python main.py
```

**Default account:** `admin` / `admin123`

## File Structure

```
vocabulary_builder/
├── main.py                # Entry point, menu system
├── auth.py                # Login & Register
├── data.py                # CSV read/write utilities
├── game1_hangman.py       # Game 1: Hangman
├── game2_definition.py    # Game 2: Definition Match
├── highscore.py           # Leaderboard
└── data/
    ├── users.csv          # User accounts & scores
    └── words.csv          # Word bank (45 words)
```

## Requirements

- Python 3.10+
- No external libraries required (uses only standard library)
