import json
from typing import List, Dict, Any

def load_interview_questions(file_path: str) -> List[Dict[str, Any]]:
    """
    Load interview questions from a JSON file.

    Args:
        file_path (str): Path to the JSON file containing interview questions.

    Returns:
        List[Dict[str, Any]]: List of interview question dictionaries.
    """
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data