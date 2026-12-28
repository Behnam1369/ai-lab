import logging
import os
import requests
# from dotenv import load_dotenv

# load_dotenv()

logger = logging.getLogger(__name__)

PROVIDER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "nvidia/nemotron-3.5-super-vl:free"
API_KEY = os.getenv("OPENROUTER_API_KEY")

class LLMError(Exception):
    "Raised when the provider call fails or returns an unusable response."


def call_llm(text: str) -> str:
    payload = {
        "model": MODEL,
        "messages": [ { "role": "user", "content": f"please generate a short summary of this text: \n {text} " } ],
    }
    headers = {"authorization": f"bearer {API_KEY}"}

    try:
        response = requests.post( PROVIDER_URL, headers=headers, json=payload, timeout=10 )
        if response.status_code != 200:
            logger.error(
                "Provider returned status %s: %s",
                response.status_code,
                response.text,
            )
            raise LLMError("Provider returned a non-200 status")
        
        try:
            summary = response.json()["choices"][0]["message"]["content"]

            if not isinstance(summary, str) or not summary.strip():
                logger.error(
                    "Provider returned an empty summary (status %s): %s",
                    response.status_code,
                    response.text,
                )
                raise LLMError("Provider returned an empty summary")

            return summary
        except (ValueError, KeyError, IndexError, TypeError):
            logger.error(
                "Provider returned an unexpected body (status %s): %s",
                response.status_code,
                response.text,
            )
            raise LLMError("Provider returned an unexpected body")


    except requests.RequestException:
        logger.exception("Provider request failed")
        raise LLMError("Provider request failed")

