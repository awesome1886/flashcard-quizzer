# AI Interaction Log

## 1. Project Setup
**Prompt:** "Create a folder structure for a Python CLI app: data, utils, tests, docs. Initialize a virtual environment."
**Result:** Created folders and venv.

## 2. Data Loader Implementation
**Prompt:** "Create `utils/file_handler.py`. Define a function `load_flashcards` that handles JSON input (list or wrapper dict) and includes error handling for FileNotFoundError and JSONDecodeError. Use Type Hints."
**Result:** Generated file_handler.py with try/except blocks and type validation.

## 3. Core Logic (Strategy Pattern)
**Prompt:** "Implement the Strategy Pattern in `utils/quiz_engine.py`. Create `QuizMode` abstract class and `SequentialMode`, `RandomMode`, `AdaptiveMode` subclasses. Use a Factory pattern to select the mode."
**Result:** Generated quiz_engine.py with abstract base classes and factory logic.

## 4. CLI Implementation
**Prompt:** "Implement `main.py` using argparse. It should integrate the data loader and quiz engine, run a game loop, and show statistics at the end."
**Result:** Generated main.py with argument parsing and the game loop.

## 5. Testing
**Prompt:** "Generate a pytest suite covering data loading, factory logic, and quiz modes. Aim for 80% coverage."
**Result:** Created comprehensive tests in the `tests/` directory. Verified passing status.