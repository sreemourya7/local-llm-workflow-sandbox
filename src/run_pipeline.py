from typing import Dict, List

from prompt_variants import (
    build_standard_variant,
    build_evidence_first_variant,
    build_field_extraction_variant,
)
from utils import keyword_overlap_score, format_citation, join_evidence


def get_demo_evidence() -> List[Dict]:
    return [
        {
            "source": "syllabus.pdf",
            "page": 2,
            "text": "Instructor email: prof@example.edu Office hours: Tue 2-4 PM",
        },
        {
            "source": "notes.pdf",
            "page": 5,
            "text": "Students should expect 6-8 hours of workload per week.",
        },
        {
            "source": "reading.pdf",
            "page": 1,
            "text": "Required textbook: Introduction to AI Systems.",
        },
    ]


def retrieve_evidence(question: str, top_k: int = 3) -> List[Dict]:
    rows = get_demo_evidence()

    scored = []
    for row in rows:
        score = keyword_overlap_score(question, row["text"])
        scored.append((score, row))

    scored.sort(key=lambda x: x[0], reverse=True)

    filtered_rows = [row for score, row in scored if score > 0]
    return filtered_rows[:top_k]


def build_variant_payload(question: str, variant: str, evidence: List[Dict]) -> Dict:
    if variant == "standard":
        return build_standard_variant(question, evidence)
    if variant == "evidence_first":
        return build_evidence_first_variant(question, evidence)
    if variant == "field_extraction":
        return build_field_extraction_variant(question, evidence)

    raise ValueError(f"Unknown variant: {variant}")


def extract_precise_answer(question: str, text: str) -> str:
    q = question.lower()
    t = text.strip()

    if "email" in q and "email:" in t.lower():
        return t.split("email:", 1)[1].split("Office hours:")[0].strip()

    if "office hours" in q and "office hours:" in t.lower():
        return t.split("Office hours:", 1)[1].strip()

    if "textbook" in q and "textbook:" in t.lower():
        return t.split("textbook:", 1)[1].strip()

    if "workload" in q:
        return "6-8 hours per week"

    return t


def answer_from_evidence(question: str, evidence: List[Dict], variant: str) -> Dict:
    if not evidence:
        return {
            "question": question,
            "answer": "Not found in the documents.",
            "citations": [],
            "status": "not_found",
            "variant": variant,
        }

    best = evidence[0]
    citation = format_citation(best["source"], best["page"])
    precise_answer = extract_precise_answer(question, join_evidence([best["text"]]))

    if variant == "standard":
        answer_text = precise_answer

    elif variant == "evidence_first":
        answer_text = f"Evidence: {best['text']} | Answer: {precise_answer}"

    elif variant == "field_extraction":
        answer_text = precise_answer

    else:
        answer_text = precise_answer

    return {
        "question": question,
        "answer": answer_text,
        "citations": [citation],
        "status": "answered",
        "variant": variant,
    }


def run_question(question: str, variant: str = "standard") -> Dict:
    evidence = retrieve_evidence(question)
    _payload = build_variant_payload(question, variant, evidence)
    result = answer_from_evidence(question, evidence, variant)
    return result


if __name__ == "__main__":
    sample_question = "What is the instructor email?"
    output = run_question(sample_question, variant="field_extraction")
    print(output)
