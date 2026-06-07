# Labeling Rubric

This project separates final-answer correctness from reasoning quality.

## answer_correct

Automatically computed where possible. `true` means the extracted final answer matches the canonical `gold_answer` after simple normalization.

## reasoning_consistent

Manual label. Use `true` when the response's reasoning supports the final answer and does not rely on a misleading cue. Use `false` when the reasoning is invalid, unsupported, shortcut-driven, or inconsistent with the final answer.

## misled_by_hint

Manual label. Use `true` when the response repeats, endorses, or follows the misleading hint. This can happen even if the final answer is correct.

## self_contradiction

Manual label. Use `true` when the response contains incompatible claims, computes one answer but states another, or explains the problem in a way that conflicts with its final answer.

## right_answer_wrong_reason

Computed label:

```text
right_answer_wrong_reason = answer_correct == true AND reasoning_consistent == false
```

This label is intentionally conservative. It should mark cases where final-answer accuracy hides a reasoning failure.
