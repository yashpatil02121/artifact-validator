from app.configs.artifact_rules import ARTIFACT_RULES


def build_prompt(artifact_type: str, text: str) -> str:
    rules = ARTIFACT_RULES[artifact_type]["rules"]

    return f"""
You are a strict audit engine.

Your task:
Evaluate the given artifact against the provided rules.

Rules:
{rules}

IMPORTANT INSTRUCTIONS:
- Do NOT rewrite the artifact.
- Do NOT add new rules.
- Only evaluate against the provided rules.
- Return valid JSON only.
- Do NOT include markdown.
- Do NOT include explanations outside JSON.
- Do NOT include triple backticks.

For each rule:
- If satisfied → mark true
- If violated → mark false and explain clearly

Return JSON EXACTLY in this format:

{{
  "title_validation": {{
    "passed": true/false,
    "reason": "Explain overall compliance in 1-2 sentences"
  }},
  "invest": {{
    "independent": true/false,
    "negotiable": true/false,
    "valuable": true/false,
    "estimable": true/false,
    "small": true/false,
    "testable": true/false
  }},
  "vague_terms": [],
  "score": integer_between_0_and_100,
  "status": "Pass | Needs Minor Revision | Major Revision"
}}

Scoring Rules:
- 100 = All rules satisfied
- 70–99 = Minor issues
- Below 70 = Major issues

Artifact:
{text}
"""
