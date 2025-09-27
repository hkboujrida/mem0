import logging
from typing import List

from app.database import SessionLocal
from app.utils.prompts import MEMORY_CATEGORIZATION_PROMPT
from dotenv import load_dotenv
from mem0.utils.factory import LlmFactory
from pydantic import BaseModel
from tenacity import retry, stop_after_attempt, wait_exponential
import json
from sqlalchemy import text

load_dotenv()


class MemoryCategories(BaseModel):
    categories: List[str]


def _get_llm_config():
    """Get LLM configuration from database."""
    db = SessionLocal()
    # Query the configs table directly
    result = db.execute(text("SELECT value FROM configs WHERE key = 'main'")).first()
    
    if result:
        config_value = json.loads(result[0])
        db.close()
        if "mem0" in config_value and "llm" in config_value["mem0"]:
            return config_value["mem0"]["llm"]
    
    db.close()
    
   

# Initialize LLM once
_llm_config = _get_llm_config()
llm = LlmFactory.create(_llm_config["provider"], _llm_config["config"])


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=15))
def get_categories_for_memory(memory: str) -> List[str]:
    try:
        messages = [
            {"role": "system", "content": MEMORY_CATEGORIZATION_PROMPT},
            {"role": "user", "content": memory}
        ]

        # Use the configured LLM with JSON format
        response = llm.generate_response(
            messages=messages,
            response_format={"type": "json_object"}
        )

        # Parse the JSON response
        parsed_data = json.loads(response)
        categories = parsed_data.get("categories", [])
        
        return [cat.strip().lower() for cat in categories]

    except Exception as e:
        logging.error(f"[ERROR] Failed to get categories: {e}")
        raise
