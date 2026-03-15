from typing import Dict, List


def build_standard_variant(question: str, evidence: List[Dict]) -> Dict:
    return {
        "variant": "standard",
        "instruction": (
            "Answer the question using the retrieved evidence. "
            "Keep the answer concise and grounded."
        ),
        "question": question,
        "evidence": evidence,
    }


def build_evidence_first_variant(question: str, evidence: List[Dict]) -> Dict:
    return {
        "variant": "evidence_first",
        "instruction": (
            "First identify the most relevant evidence. "
            "Then answer only if the evidence supports it. "
            "If the evidence is insufficient, say not found."
        ),
        "question": question,
        "evidence": evidence,
    }


def build_field_extraction_variant(question: str, evidence: List[Dict]) -> Dict:
    return {
        "variant": "field_extraction",
        "instruction": (
            "Extract the requested field exactly when possible "
            "(for example email, phone, office hours, textbook, prerequisites). "
            "If not clearly present, return not found."
        ),
        "question": question,
        "evidence": evidence,
    }
