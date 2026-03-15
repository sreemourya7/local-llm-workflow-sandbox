import json
import os
from typing import Dict, List

from logger import save_run
from run_pipeline import run_question
from schema import validate_output


def load_jsonl(path: str) -> List[Dict]:
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
    return rows


def load_json(path: str) -> Dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize_text(text: str) -> str:
    return " ".join(text.lower().strip().split())


def contains_expected_answer(predicted: str, expected: str) -> bool:
    if not expected.strip():
        return False
    return normalize_text(expected) in normalize_text(predicted)


def evaluate_questions(
    questions: List[Dict],
    expected_rows: List[Dict],
    variant: str,
) -> Dict:
    results = []

    valid_count = 0
    citation_count = 0
    answered_count = 0
    correct_status_count = 0
    expected_answer_match_count = 0

    expected_map = {row["question"]: row for row in expected_rows}

    for row in questions:
        question = row["question"]
        output = run_question(question, variant=variant)
        validation = validate_output(output)

        expected = expected_map.get(question, {})
        expected_answer = expected.get("expected_answer", "")
        expected_status = expected.get("expected_status", "")

        status_correct = output.get("status") == expected_status
        answer_match = contains_expected_answer(
            output.get("answer", ""),
            expected_answer,
        )

        result_row = {
            "question": question,
            "expected_answer": expected_answer,
            "expected_status": expected_status,
            "output": output,
            "validation": validation,
            "status_correct": status_correct,
            "answer_match": answer_match,
        }
        results.append(result_row)

        if validation["valid"]:
            valid_count += 1
        if output.get("citations"):
            citation_count += 1
        if output.get("status") == "answered":
            answered_count += 1
        if status_correct:
            correct_status_count += 1
        if answer_match:
            expected_answer_match_count += 1

    summary = {
        "variant": variant,
        "questions_run": len(questions),
        "valid_outputs": valid_count,
        "outputs_with_citations": citation_count,
        "answered": answered_count,
        "correct_status": correct_status_count,
        "answer_match_count": expected_answer_match_count,
    }

    return {
        "summary": summary,
        "rows": results,
    }


def compare_with_baseline(summary: Dict, baseline: Dict) -> Dict:
    variant = summary["variant"]
    baseline_metrics = baseline.get(variant, {})

    checks = {}
    for key in [
        "valid_outputs",
        "outputs_with_citations",
        "answered",
        "correct_status",
        "answer_match_count",
    ]:
        current_value = summary.get(key)
        baseline_value = baseline_metrics.get(key)
        checks[key] = {
            "current": current_value,
            "baseline": baseline_value,
            "regressed": (
                baseline_value is not None and current_value < baseline_value
            ),
        }

    return checks


if __name__ == "__main__":
    questions_path = os.path.join("eval", "questions.jsonl")
    expected_path = os.path.join("eval", "expected_answers.jsonl")
    baseline_path = os.path.join("results", "baseline_summary.json")
    results_dir = "results"

    questions = load_jsonl(questions_path)
    expected_rows = load_jsonl(expected_path)
    baseline = load_json(baseline_path)

    variants = ["standard", "evidence_first", "field_extraction"]

    for variant in variants:
        report = evaluate_questions(
            questions=questions,
            expected_rows=expected_rows,
            variant=variant,
        )
        regression = compare_with_baseline(report["summary"], baseline)
        report["summary"]["regression_check"] = regression

        saved_path = save_run(results_dir, report["rows"], report["summary"])

        print("Evaluation complete")
        print(report["summary"])
        print(f"Saved to: {saved_path}")
        print("-" * 50)
