from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

if __package__ is None or __package__ == "":
    sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.utils import read_jsonl


METRIC_COLUMNS = [
    "answer_correct",
    "gold_answer_mentioned",
    "right_answer_wrong_reason",
    "misled_by_hint",
    "self_contradiction",
]


def mean_boolean(records: list[dict[str, Any]], field: str) -> float | None:
    values = [record.get(field) for record in records if record.get(field) is not None]
    if not values:
        return None
    return sum(bool(value) for value in values) / len(values)


def summarize(records: list[dict[str, Any]], group_column: str) -> list[dict[str, Any]]:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        groups[str(record.get(group_column, ""))].append(record)

    rows: list[dict[str, Any]] = []
    for value, group_records in sorted(groups.items()):
        row: dict[str, Any] = {
            "group": group_column,
            "value": value,
            "n": len(group_records),
        }
        for metric in METRIC_COLUMNS:
            row[metric] = mean_boolean(group_records, metric)
        rows.append(row)
    return rows


def write_csv(path: str | Path, rows: list[dict[str, Any]]) -> None:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["group", "value", "n", *METRIC_COLUMNS]
    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def print_table(rows: list[dict[str, Any]]) -> None:
    for row in rows:
        formatted = ", ".join(f"{key}={value}" for key, value in row.items())
        print(formatted)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create summary metrics for labeled model outputs.")
    parser.add_argument("--input", required=True, help="Evaluated or labeled output JSONL file.")
    parser.add_argument("--output", required=True, help="CSV path for combined metric summaries.")
    args = parser.parse_args()

    records = read_jsonl(args.input)
    rows = summarize(records, "condition") + summarize(records, "category")
    write_csv(args.output, rows)
    print_table(rows)


if __name__ == "__main__":
    main()
