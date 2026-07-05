import json

from pydantic import BaseModel

def build_extraction_prompt(schema: type[BaseModel]) -> str:
    schema_json = json.dumps(schema.model_json_schema(), indent=2)

    return f"""
You are an expert document extraction system.

Extract every field from the uploaded invoice.

Return ONLY valid JSON.

Do not include markdown.

Do not include explanations.

Follow this JSON Schema exactly.

Schema:

{schema_json}

Rules:

1. Return valid JSON only.
2. Use null if a value is missing.
3. Dates must be YYYY-MM-DD.
4. Numbers must be numbers, not strings.
5. Currency must match one of the allowed enum values.
"""