import argparse
import sys
import colorama
from colorama import Fore, Style
from utils.file_handler import load_flashcards
from utils.quiz_engine import QuizFactory

def main():
    # Initialize colorama for colored text
    colorama.init(autoreset=True)

    # 1. Setup Argument Parser
    parser = argparse.ArgumentParser(description="Flashcard Quizzer CLI")
    parser.add_argument("-f", "--file", required=True, help="Path to the JSON flashcard file")
    parser.add_argument("-m", "--mode", default="sequential", choices=["sequential", "random", "adaptive"],
                        help="Quiz mode: sequential, random, or adaptive")
    parser.add_argument("--stats", action="store_true", help="Show stats at the end")
    
    args = parser.parse_args()

    # 2. Load Data
    print(f"{Fore.CYAN}Loading flashcards from {args.file}...")
    cards = load_flashcards(args.file)
    
    if not cards:
        print(f"{Fore.RED}No cards loaded. Exiting.")
        sys.exit(1)

    # 3. Initialize Quiz Engine (Factory Pattern)
    try:
        quiz = QuizFactory.get_mode(args.mode, cards)
    except ValueError as e:
        print(f"{Fore.RED}Error: {e}")
        sys.exit(1)

    print(f"{Fore.GREEN}Starting quiz in {args.mode.upper()} mode with {len(cards)} cards.")
    print("-" * 40)

    # 4. Main Game Loop
    correct_count = 0
    total_attempted = 0

    try:
        while True:
            card = quiz.get_next_card()
            if not card:
                break # Quiz finished

            total_attempted += 1
            print(f"\n{Fore.YELLOW}Question: {card['front']}")
            user_input = input("Your Answer: ").strip()

            if user_input.lower() == "exit":
                print("\nExiting quiz...")
                break

            # Check Answer (Case-insensitive)
            is_correct = user_input.lower() == card['back'].lower()
            quiz.record_result(card, is_correct)

            if is_correct:
                print(f"{Fore.GREEN}Correct!")
                correct_count += 1
            else:
                print(f"{Fore.RED}Incorrect! The answer was: {card['back']}")

    except KeyboardInterrupt:
        print("\n\nQuiz interrupted.")

    # 5. Session Stats
    print("\n" + "=" * 30)
    print(f"{Fore.BLUE}SESSION SUMMARY")
    print("=" * 30)
    print(f"Total Questions: {total_attempted}")
    print(f"Correct Answers: {correct_count}")
    
    if total_attempted > 0:
        accuracy = (correct_count / total_attempted) * 100
        print(f"Accuracy:        {accuracy:.1f}%")
    else:
        print("Accuracy:        N/A")

    if quiz.missed_terms:
        print("\nTerms to Review:")
        for term in set(quiz.missed_terms):
            print(f"- {term}")

if __name__ == "__main__":
    main()