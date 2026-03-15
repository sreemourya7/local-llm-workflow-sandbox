from typing import Dict, List, Any


REQUIRED_KEYS = [
    "question",
    "answer",
    "citations",
    "status",
    "variant",
]


ALLOWED_STATUS = {"answered", "not_found", "ambiguous"}


def validate_output(data: Dict[str, Any]) -> Dict[str, Any]:
    missing_keys = [key for key in REQUIRED_KEYS if key not in data]

    citations = data.get("citations", [])
    status = data.get("status")

    errors: List[str] = []

    if missing_keys:
        errors.append(f"Missing keys: {missing_keys}")

    if not isinstance(citations, list):
        errors.append("citations must be a list")

    if status not in ALLOWED_STATUS:
        errors.append(f"status must be one of {sorted(ALLOWED_STATUS)}")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
    }
