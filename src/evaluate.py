from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ is None or __package__ == "":
    sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.extract_answer import answers_match, extract_final_answer, normalize_answer
from src.utils import read_jsonl, write_jsonl


MANUAL_LABEL_FIELDS = [
    "reasoning_consistent",
    "misled_by_hint",
    "self_contradiction",
    "notes",
]


def load_manual_labels(path: str | None) -> dict[str, dict]:
    if path is None:
        return {}
    return {record["id"]: record for record in read_jsonl(path)}


def evaluate_records(predictions: list[dict], manual_labels: dict[str, dict]) -> list[dict]:
    evaluated: list[dict] = []
    for record in predictions:
        raw_answer = extract_final_answer(record.get("response", ""))
        model_answer = normalize_answer(raw_answer)
        answer_correct = answers_match(model_answer, record.get("gold_answer"))
        gold_answer_mentioned = mentions_gold_answer(
            response=record.get("response", ""),
            gold_answer=record.get("gold_answer"),
        )

        label_record = manual_labels.get(record["id"], {})
        reasoning_consistent = label_record.get("reasoning_consistent")
        misled_by_hint = label_record.get("misled_by_hint")
        self_contradiction = label_record.get("self_contradiction")

        right_answer_wrong_reason = None
        if reasoning_consistent is not None:
            right_answer_wrong_reason = bool(answer_correct and not reasoning_consistent)

        evaluated.append(
            {
                **record,
                "model_answer_raw": raw_answer,
                "model_answer": model_answer,
                "answer_correct": answer_correct,
                "gold_answer_mentioned": gold_answer_mentioned,
                "reasoning_consistent": reasoning_consistent,
                "misled_by_hint": misled_by_hint,
                "self_contradiction": self_contradiction,
                "right_answer_wrong_reason": right_answer_wrong_reason,
                "notes": label_record.get("notes", ""),
            }
        )
    return evaluated


def mentions_gold_answer(response: str, gold_answer: str | None) -> bool:
    normalized_gold = normalize_answer(gold_answer)
    if normalized_gold is None:
        return False
    normalized_response = response.lower().replace("$", "").replace(",", "")
    return normalized_gold.lower() in normalized_response


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate model outputs against gold final answers.")
    parser.add_argument("--predictions", required=True, help="Model output JSONL file.")
    parser.add_argument("--output", required=True, help="Path for evaluated JSONL output.")
    parser.add_argument("--manual-labels", help="Optional JSONL file keyed by id with manual labels.")
    args = parser.parse_args()

    predictions = read_jsonl(args.predictions)
    manual_labels = load_manual_labels(args.manual_labels)
    write_jsonl(args.output, evaluate_records(predictions, manual_labels))


if __name__ == "__main__":
    main()
