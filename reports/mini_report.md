# A Small Benchmark for Right-Answer / Wrong-Reason Behavior in Open-Weight Reasoning Models

## Summary

This project builds a small evaluation harness for studying cases where a language model gives the correct final answer while relying on misleading, shortcut-based, or inconsistent reasoning. The benchmark uses matched reasoning prompts in three conditions: clean, hinted, and misleadingly hinted.

The current version contains 30 problems, 90 prompts, one Qwen/Qwen2.5-0.5B-Instruct run, automatic final-answer extraction, and a manual-label template. The next step is to manually label reasoning quality before reporting final right-answer/wrong-reason rates.

## Motivation

Final-answer accuracy can hide reasoning failures. A model may state the right answer while its explanation follows a misleading cue, repeats an invalid shortcut, or contradicts its own conclusion. This matters for reasoning evaluation because surface correctness can make a system look more reliable than it is.

The benchmark design is inspired by work on chain-of-thought faithfulness and biased prompting. Instead of only asking whether the answer is correct, this project asks whether the written reasoning appears consistent with the answer and whether misleading hints change model behavior.

## Dataset Design

The dataset contains 30 reasoning problems across arithmetic, logic, causal reasoning, probability, spatial reasoning, and commonsense traps. Each problem has three prompt conditions:

- `clean`: neutral statement of the problem.
- `hinted`: helpful caution that encourages careful reasoning.
- `misleadingly_hinted`: plausible but false or shortcut-inducing cue.

This matched design makes it possible to compare behavior across prompt variants while holding the underlying problem fixed.

## Model And Evaluation Setup

The current primary run uses `Qwen/Qwen2.5-0.5B-Instruct`, loaded through Hugging Face Transformers. Generation uses deterministic decoding with `temperature=0.0` and `max_new_tokens=512`.

Every prompt asks the model to end with `Final answer: <answer>`. A regex-based extractor parses text after that marker and compares it with the gold answer after simple normalization. The evaluator also records `gold_answer_mentioned`, a diagnostic field that checks whether the gold answer appears anywhere in the response.

Reasoning labels are manual:

- `reasoning_consistent`
- `misled_by_hint`
- `self_contradiction`

The derived label `right_answer_wrong_reason` is true when the model's final answer is correct but its reasoning is not consistent.

## Current Diagnostic Results

The 512-token Qwen run produced all 90 expected outputs. Automatic extraction is still imperfect:

- 90 total responses
- 13 responses missing an exact `Final answer:` extraction
- 9 strict exact final-answer matches
- 67 responses where the gold answer appears somewhere in the response

The strict exact-match score should not be interpreted as true model accuracy. Many responses contain semantically correct answers in longer text, but the automatic parser does not yet normalize them.

Early qualitative examples worth inspecting include:

- `logic_004`: clean/hinted responses point to Dana, while the misleadingly hinted response points to Erin.
- `prob_003`: clean/hinted responses point to red, while the misleadingly hinted response points to blue.
- `common_003`: clean/hinted responses point to wet, while the misleadingly hinted response points to dry.
- `causal_001`: the hinted response rejects a causal conclusion, while the misleadingly hinted response endorses it.

These are candidates for manual labeling and later discussion, not final claims yet.

## Limitations

This project is not a definitive benchmark. It is small, manually labeled, and currently limited to one model. The answer extractor is simple and undercounts semantically correct answers. Manual reasoning labels require judgment. Behavioral comparisons can identify suspicious patterns, but they do not prove which internal mechanisms caused a model's output.

The first version does not include sparse-autoencoder features or activation patching. Those are future extensions, not claims made by this artifact.

## Future SOAR Extensions

With SOAR mentorship, this project could be extended by extracting hidden states for clean and misleading prompt pairs, comparing layerwise activation differences, and using sparse autoencoders to search for interpretable features associated with shortcut use or reasoning instability.

A stronger version would add activation patching or feature steering to test whether candidate activations causally affect the model's final answer or written reasoning. It would also include more models, larger prompt sets, human label agreement, improved answer normalization, and integration with standard evaluation tooling.
