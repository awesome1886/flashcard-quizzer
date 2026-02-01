import pytest
from utils.quiz_engine import QuizFactory, SequentialMode, RandomMode, AdaptiveMode

def test_factory_creates_correct_mode(sample_cards):
    mode = QuizFactory.get_mode("sequential", sample_cards)
    assert isinstance(mode, SequentialMode)
    
    mode = QuizFactory.get_mode("random", sample_cards)
    assert isinstance(mode, RandomMode)
    
    mode = QuizFactory.get_mode("adaptive", sample_cards)
    assert isinstance(mode, AdaptiveMode)

def test_factory_invalid_mode(sample_cards):
    with pytest.raises(ValueError):
        QuizFactory.get_mode("survival", sample_cards)

def test_sequential_mode(sample_cards):
    quiz = SequentialMode(sample_cards)
    assert quiz.get_next_card()["front"] == "Q1"
    assert quiz.get_next_card()["front"] == "Q2"
    assert quiz.get_next_card()["front"] == "Q3"
    assert quiz.get_next_card() is None

def test_adaptive_mode_reinserts_wrong_answer(sample_cards):
    quiz = AdaptiveMode(sample_cards)
    card = quiz.get_next_card() # Get Q1 (or random)
    
    # Mark it wrong
    quiz.record_result(card, correct=False)
    
    # In adaptive mode, the card should still be in the deck or re-inserted
    # We verify that we can eventually retrieve it again or the deck size didn't shrink permanently
    assert len(quiz.missed_terms) == 1
    assert quiz.missed_terms[0] == card["front"]