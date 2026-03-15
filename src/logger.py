import json
import os
from datetime import datetime
from typing import Any, Dict, List


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def save_json(path: str, data: Any) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_json(path: str) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def make_run_filename(prefix: str = "run", variant: str = "default") -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_variant = variant.replace(" ", "_")
    return f"{prefix}_{safe_variant}_{timestamp}.json"


def save_run(
    results_dir: str, rows: List[Dict[str, Any]], summary: Dict[str, Any]
) -> str:
    ensure_dir(results_dir)

    variant = summary.get("variant", "default")

    payload = {
        "summary": summary,
        "rows": rows,
    }

    filename = make_run_filename("eval", variant)
    full_path = os.path.join(results_dir, filename)
    save_json(full_path, payload)
    return full_path
