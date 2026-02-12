from app.configs.artifact_rules import ARTIFACT_RULES

def build_prompt(artifact_type: str, text: str) -> str:
    rules = ARTIFACT_RULES[artifact_type]["rules"]

    return f"""
You are a strict structured evaluation engine.

{rules}

You MUST return valid JSON only.
Do NOT include markdown.
Do NOT include explanations outside JSON.
Do NOT include triple backticks.

Return JSON matching EXACTLY this schema:

{{
  "title_validation": {{
    "passed": true,
    "reason": "string"
  }},
  "invest": {{
    "independent": true/false,
    "negotiable": true/false,
    "valuable": true/false,
    "estimable": true/false,
    "small": true/false,
    "testable": true/false
  }},
  "vague_terms": ["string"],
  "score": 0,
  "status": "Pass | Needs Minor Revision | Major Revision"
}}

Artifact:
{text}
"""
