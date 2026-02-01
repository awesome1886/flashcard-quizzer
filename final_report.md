# Final Project Report: Flashcard Quizzer

## Design Choices
I chose to implement the **Strategy Pattern** for the quiz logic. This allows the application to switch between `Sequential`, `Random`, and `Adaptive` modes easily without using complex `if/else` chains in the main loop.

I also used the **Factory Pattern** (`QuizFactory`) to handle the creation of these modes based on user string input from the CLI. This adheres to the Open/Closed Principle—we can add a new mode later just by adding a new class and updating the factory, without touching the main application code.

## Challenges
One challenge was ensuring the data loader could handle different JSON formats (lists vs dictionaries). I solved this by adding type checking in `file_handler.py` to inspect the loaded JSON structure before processing.

Another challenge was configuring the testing environment in the cloud workspace. I had to ensure `pytest` could locate the `utils` module by adding an `__init__.py` file.

## AI Collaboration
I used AI to generate the boilerplate code for the classes and the test suite. The AI was particularly helpful in writing the `argparse` logic and generating the test fixtures, which saved significant time. I reviewed the code to ensure it met PEP 8 standards and included proper error handling.