from utils.file_handler import load_flashcards

def test_load_valid_flashcards(valid_json_file):
    cards = load_flashcards(valid_json_file)
    assert len(cards) == 2
    assert cards[0]["front"] == "Q1"

def test_load_missing_file():
    cards = load_flashcards("non_existent_file.json")
    assert cards == []

def test_load_invalid_json(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text("{ this is not json }")
    cards = load_flashcards(str(p))
    assert cards == []