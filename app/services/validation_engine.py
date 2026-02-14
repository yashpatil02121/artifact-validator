import json
import re

from app.services.prompt_builder import build_prompt
from app.services.llm_client import call_llm
from app.models.response_models import ValidationResponse


def clean_json(raw_text: str) -> str:
    # Remove markdown fences if Gemini adds them
    cleaned = re.sub(r"```json|```", "", raw_text)
    return cleaned.strip()


def validate_artifact(artifact_type: str, text: str) -> ValidationResponse:
    prompt = build_prompt(artifact_type, text)

    raw_result = call_llm(prompt)

    print("RAW GEMINI RESPONSE:\n", raw_result)

    cleaned = clean_json(raw_result)

    try:
        parsed = json.loads(cleaned)

        # Extra safety: ensure required keys exist
        required_keys = ["title_validation", "invest", "vague_terms", "score", "status"]
        for key in required_keys:
            if key not in parsed:
                raise ValueError(f"Missing key: {key}")

        validated = ValidationResponse(**parsed)
        return validated

    except Exception as e:
        print("JSON Parsing Failed:", cleaned)
        raise ValueError(f"Invalid LLM JSON output: {e}")

