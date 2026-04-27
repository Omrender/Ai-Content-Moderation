import os
import json
import logging
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables
env_path = os.path.join(os.path.dirname(__file__), "..", "..", ".env")
load_dotenv(env_path)

_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
_key = os.getenv("AZURE_OPENAI_KEY")
_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")

logging.info(f"Azure OpenAI Endpoint: {_endpoint}")


def _get_client() -> AzureOpenAI:
    if not _endpoint or not _key:
        raise ValueError(
            f"AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_KEY must be set. "
            f"Endpoint: {_endpoint}, Key: {'set' if _key else 'not set'}"
        )
    return AzureOpenAI(
        azure_endpoint=_endpoint,
        api_key=_key,
        api_version="2024-06-01",
    )


def get_gpt_analysis(text: str, safety_results: dict) -> dict:
    """Use GPT to provide a contextual explanation of the moderation results."""
    try:
        client = _get_client()
        system_prompt = (
            "You are a content moderation assistant. Given a piece of text and its "
            "Azure Content Safety severity scores, provide:\n"
            "1. A brief summary of the content.\n"
            "2. A suggested action: 'allow', 'flag', or 'block'.\n"
            "3. A short explanation of why.\n\n"
            "Respond ONLY with valid JSON in this format:\n"
            '{"summary": "...", "suggested_action": "allow|flag|block", "explanation": "..."}'
        )
        user_prompt = (
            f"Text to analyze:\n\"{text}\"\n\n"
            f"Content Safety scores: {json.dumps(safety_results)}\n\n"
            "Provide your analysis as JSON."
        )
        response = client.chat.completions.create(
            model=_deployment,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.2,
            max_completion_tokens=300,
        )
        raw = response.choices[0].message.content.strip()
        # Strip markdown code fences if present
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[1] if "\n" in raw else raw[3:]
        if raw.endswith("```"):
            raw = raw[:-3]
        raw = raw.strip()
        result = json.loads(raw)
        logging.info(f"GPT analysis completed: {result}")
        return result
    except Exception as e:
        logging.error(f"Error in get_gpt_analysis: {e}", exc_info=True)
        raise