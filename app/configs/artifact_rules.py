ARTIFACT_RULES = {
        "user_story": {
            "rules": """
    Evaluate strictly:

    1. Title format must follow: [Actor] – [Action] – [Benefit]
    2. Description must follow: As a / I want / So that
    3. Check INVEST compliance
    4. Acceptance criteria must be measurable
    5. Detect vague language
    """
        },
        "adr": {
            "rules": """
    Evaluate strictly:

    1. Context section clarity
    2. Decision clearly stated
    3. Alternatives considered
    4. Trade-offs discussed
    5. Consequences explained
    6. No vague architectural claims
    """
    },
    "adr": {
        "name": "ADR Validator",
        "rules": """
        Evaluate:
        1. Context clarity
        2. Decision statement
        3. Alternatives considered
        4. Trade-offs
        5. Consequences
        """,
        "output_format": """
        Context:
        ✔/✘

        Overall Score:
        X/100

        Status:
        ...
        """
    }
}
