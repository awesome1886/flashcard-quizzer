import json
import sys
from typing import List, Dict, Any, Union

def load_flashcards(file_path: str) -> List[Dict[str, str]]:
    """
    Load flashcards from a JSON file.
    Supports both list format [...] and object format {"cards": [...]}.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Handle wrapper object format {"cards": [...]}
        if isinstance(data, dict) and "cards" in data:
            return data["cards"]
        # Handle direct list format [...]
        elif isinstance(data, list):
            return data
        else:
            print(f"Error: Invalid JSON structure in '{file_path}'. Expected a list or 'cards' key.")
            return []
            
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return []
    except json.JSONDecodeError:
        print(f"Error: File '{file_path}' contains invalid JSON.")
        return []
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return []