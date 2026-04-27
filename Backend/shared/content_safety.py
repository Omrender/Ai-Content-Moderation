import os
import logging
from dotenv import load_dotenv
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import AnalyzeTextOptions
from azure.core.credentials import AzureKeyCredential

# Load environment variables
env_path = os.path.join(os.path.dirname(__file__), "..", "..", ".env")
load_dotenv(env_path)

_endpoint = os.getenv("CONTENT_SAFETY_ENDPOINT")
_key = os.getenv("CONTENT_SAFETY_KEY")

logging.info(f"Content Safety Endpoint: {_endpoint}")


def _get_client() -> ContentSafetyClient:
    if not _endpoint or not _key:
        raise ValueError(
            f"CONTENT_SAFETY_ENDPOINT and CONTENT_SAFETY_KEY must be set. "
            f"Endpoint: {_endpoint}, Key: {'set' if _key else 'not set'}"
        )
    return ContentSafetyClient(_endpoint, AzureKeyCredential(_key))


def analyze_text(text: str) -> dict:
    """Analyze text with Azure Content Safety.
    Returns a dict mapping category names to {'severity': int, ...}.
    """
    try:
        client = _get_client()
        request = AnalyzeTextOptions(text=text)
        response = client.analyze_text(request)
        results = {}
        
        if hasattr(response, 'categories_analysis') and response.categories_analysis:
            for item in response.categories_analysis:
                category_name = item.category.value.lower() if hasattr(item.category, 'value') else str(item.category).lower()
                severity = item.severity if hasattr(item, 'severity') else 0
                results[category_name] = severity
        
        logging.info(f"Content Safety analysis completed. Results: {results}")
        return results
    except Exception as e:
        logging.error(f"Error in analyze_text: {e}", exc_info=True)
        raise