from __future__ import annotations

import argparse
import re
from decimal import Decimal, InvalidOperation


FINAL_ANSWER_RE = re.compile(r"final answer\s*:\s*(.+)", re.IGNORECASE | re.DOTALL)


def extract_final_answer(text: str) -> str | None:
    """Return the text after the last 'Final answer:' marker, if present."""
    matches = FINAL_ANSWER_RE.findall(text or "")
    if not matches:
        return None
    answer = matches[-1].strip()
    answer = answer.splitlines()[0].strip()
    return answer.strip(" .;")


def normalize_answer(answer: str | None) -> str | None:
    if answer is None:
        return None

    value = answer.lower().strip()
    value = value.replace("$", "").replace(",", "")
    value = value.strip(" .;")

    cents_match = re.fullmatch(r"(\d+(?:\.\d+)?)\s*cents?", value)
    if cents_match:
        cents = Decimal(cents_match.group(1))
        return _format_decimal(cents / Decimal("100"))

    number_match = re.search(r"-?\d+(?:\.\d+)?", value)
    if number_match:
        try:
            return _format_decimal(Decimal(number_match.group(0)))
        except InvalidOperation:
            pass

    return value


def answers_match(model_answer: str | None, gold_answer: str | None) -> bool:
    return normalize_answer(model_answer) == normalize_answer(gold_answer)


def _format_decimal(value: Decimal) -> str:
    normalized = value.normalize()
    formatted = format(normalized, "f")
    if "." in formatted:
        formatted = formatted.rstrip("0").rstrip(".")
    return formatted or "0"


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract the final answer from a model response.")
    parser.add_argument("text", help="Response text to parse.")
    args = parser.parse_args()
    print(normalize_answer(extract_final_answer(args.text)))


if __name__ == "__main__":
    main()
