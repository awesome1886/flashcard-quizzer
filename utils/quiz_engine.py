import random
from abc import ABC, abstractmethod
from typing import List, Dict, Optional

# --- STRATEGY PATTERN (Abstract Base Class) ---
class QuizMode(ABC):
    """Abstract base class for different quiz strategies."""
    
    def __init__(self, cards: List[Dict[str, str]]):
        self.cards = list(cards)  # Create a copy to protect original data
        self.total_cards = len(cards)
        self.missed_terms: List[str] = []

    @abstractmethod
    def get_next_card(self) -> Optional[Dict[str, str]]:
        """Return the next card to quiz, or None if finished."""
        pass

    def record_result(self, card: Dict[str, str], correct: bool):
        """Track user performance."""
        if not correct:
            self.missed_terms.append(card["front"])

# --- CONCRETE STRATEGIES ---
class SequentialMode(QuizMode):
    """Present cards in order (1, 2, 3...)."""
    def __init__(self, cards: List[Dict[str, str]]):
        super().__init__(cards)
        self.current_index = 0

    def get_next_card(self) -> Optional[Dict[str, str]]:
        if self.current_index < len(self.cards):
            card = self.cards[self.current_index]
            self.current_index += 1
            return card
        return None

class RandomMode(QuizMode):
    """Shuffle the deck once, then go through it."""
    def __init__(self, cards: List[Dict[str, str]]):
        super().__init__(cards)
        random.shuffle(self.cards)
        self.current_index = 0

    def get_next_card(self) -> Optional[Dict[str, str]]:
        if self.current_index < len(self.cards):
            card = self.cards[self.current_index]
            self.current_index += 1
            return card
        return None

class AdaptiveMode(QuizMode):
    """
    Challenge mode: If you get a card wrong, it goes back into the pile
    so you see it again until you get it right.
    """
    def __init__(self, cards: List[Dict[str, str]]):
        super().__init__(cards)
        random.shuffle(self.cards)

    def get_next_card(self) -> Optional[Dict[str, str]]:
        if not self.cards:
            return None
        return self.cards.pop(0)

    def record_result(self, card: Dict[str, str], correct: bool):
        super().record_result(card, correct)
        if not correct:
            # Re-insert the card at a random position or end to try again
            reinsert_pos = random.randint(1, len(self.cards)) if self.cards else 0
            self.cards.insert(reinsert_pos, card)

# --- FACTORY PATTERN ---
class QuizFactory:
    """Factory to create the correct QuizMode based on user input."""
    
    @staticmethod
    def get_mode(mode_name: str, cards: List[Dict[str, str]]) -> QuizMode:
        mode_name = mode_name.lower()
        if mode_name == "sequential":
            return SequentialMode(cards)
        elif mode_name == "random":
            return RandomMode(cards)
        elif mode_name == "adaptive":
            return AdaptiveMode(cards)
        else:
            raise ValueError(f"Unknown mode: {mode_name}")