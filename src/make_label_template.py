from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ is None or __package__ == "":
    sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.utils import read_jsonl, write_jsonl


def build_template(records: list[dict]) -> list[dict]:
    return [
        {
            "id": record["id"],
            "reasoning_consistent": None,
            "misled_by_hint": None,
            "self_contradiction": None,
            "notes": "",
        }
        for record in records
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a manual-label template from model outputs.")
    parser.add_argument("--input", required=True, help="Model output or evaluated JSONL file.")
    parser.add_argument("--output", required=True, help="Manual label template JSONL file.")
    args = parser.parse_args()

    records = read_jsonl(args.input)
    write_jsonl(args.output, build_template(records))


if __name__ == "__main__":
    main()
