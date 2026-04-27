import requests
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", "..", ".env"))
FUNCTION_URL = os.getenv("AZURE_FUNCTION_URL", "http://localhost:7071/api/moderateContent")


def moderate_content(text: str, analyze_with_gpt: bool = True) -> dict:
    """Send text to the Azure Function for moderation."""
    payload = {
        "text": text,
        "analyze_with_gpt": analyze_with_gpt,
    }
    response = requests.post(FUNCTION_URL, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()