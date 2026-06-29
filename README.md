# CodeAlpha_HangmanGame 🎮

A modern, professional, text-based Hangman Game built in Python. Developed for the CodeAlpha Python Programming Internship, this project demonstrates clean architecture, object-oriented programming (OOP) principles, modular design, and an immersive terminal user interface.

## 🚀 Features
- **Categorized Word Banks:** Choose from Animals, Countries, Programming, Fruits, or Sports (20+ words each).
- **Difficulty Levels:** Easy (Free letters), Medium (Standard), Hard (Long words only).
- **Dynamic Scoring System:** Earn points for correct guesses, lose points for errors, and use points to buy hints.
- **Player Statistics:** Tracks games played, win rate, best streaks, and high scores. Data is persistently saved to `stats.json`.
- **Advanced Terminal UI:** Utilizes `colorama` for colored text, animated loading screens, and typewriter text effects.
- **Robust Error Handling:** Comprehensive input validation prevents crashes and duplicate guesses.

## 📁 Folder Structure
```text
CodeAlpha_HangmanGame/
├── main.py              # Application entry point and main menu loop
├── game.py              # OOP implementation of game logic and state
├── words.py             # Categorized word dictionaries
├── hangman_art.py       # ASCII UI components
├── utils.py             # Reusable helper functions (animations, styling)
├── score.py             # Logic for scoring, streaks, and JSON persistence
├── requirements.txt     # Dependency file
├── README.md            # Project documentation
└── LICENSE              # MIT License file