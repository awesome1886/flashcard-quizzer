# Flashcard Quizzer CLI

A professional Command Line Interface (CLI) tool to help you study using flashcards. It supports different quiz modes (Sequential, Random, Adaptive), loads data from JSON files, and tracks your performance session-to-session.

## Features

- **Flexible Data Loading**: Supports JSON files formatted as a list of objects or a wrapper object (`{"cards": [...]}`).
- **Multiple Quiz Modes** (Strategy Pattern):
  - `sequential`: Go through cards in order (1, 2, 3...).
  - `random`: Shuffle the deck every time.
  - `adaptive`: Prioritizes cards you get wrong so you learn faster.
- **Session Statistics**: Displays accuracy percentage and a list of missed terms at the end of the session.
- **Robust Error Handling**: Gracefully handles missing files or bad JSON syntax without crashing.

## Project Structure

```text
flashcard-quizzer/
├── data/               # JSON flashcard files
├── docs/               # Documentation & AI logs
├── tests/              # Pytest test suite
├── utils/              # Core logic modules
│   ├── file_handler.py # Data loading logic
│   └── quiz_engine.py  # Strategy & Factory patterns
├── main.py             # CLI Entry point
├── requirements.txt    # Dependencies
└── README.md           # This file