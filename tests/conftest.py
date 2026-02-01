import pytest
import json

@pytest.fixture
def valid_json_file(tmp_path):
    """Creates a temporary valid JSON file for testing."""
    data = {
        "cards": [
            {"front": "Q1", "back": "A1"},
            {"front": "Q2", "back": "A2"}
        ]
    }
    p = tmp_path / "data.json"
    p.write_text(json.dumps(data))
    return str(p)

@pytest.fixture
def sample_cards():
    """Returns a list of dictionary cards."""
    return [
        {"front": "Q1", "back": "A1"},
        {"front": "Q2", "back": "A2"},
        {"front": "Q3", "back": "A3"}
    ]