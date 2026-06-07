from __future__ import annotations

import argparse
import sys
from pathlib import Path

import torch
from tqdm import tqdm
from transformers import AutoModelForCausalLM, AutoTokenizer

if __package__ is None or __package__ == "":
    sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.utils import append_jsonl, read_jsonl


def format_prompt(tokenizer, prompt: str) -> str:
    messages = [{"role": "user", "content": prompt}]
    if hasattr(tokenizer, "apply_chat_template") and tokenizer.chat_template:
        return tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    return prompt


def generate_response(model, tokenizer, prompt: str, max_new_tokens: int, temperature: float) -> str:
    formatted_prompt = format_prompt(tokenizer, prompt)
    inputs = tokenizer(formatted_prompt, return_tensors="pt").to(model.device)
    do_sample = temperature > 0

    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=do_sample,
            temperature=temperature if do_sample else None,
            pad_token_id=tokenizer.eos_token_id,
        )

    generated_ids = output_ids[0][inputs["input_ids"].shape[-1] :]
    return tokenizer.decode(generated_ids, skip_special_tokens=True).strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an open-weight causal language model over prompt JSONL.")
    parser.add_argument("--model", default="Qwen/Qwen2.5-0.5B-Instruct", help="Hugging Face model id.")
    parser.add_argument("--input", required=True, help="Prompt JSONL file.")
    parser.add_argument("--output", required=True, help="Output JSONL file.")
    parser.add_argument("--max-new-tokens", type=int, default=256)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--limit", type=int, help="Optional number of prompts to run for smoke tests.")
    args = parser.parse_args()

    prompts = read_jsonl(args.input)
    if args.limit is not None:
        prompts = prompts[: args.limit]

    tokenizer = AutoTokenizer.from_pretrained(args.model)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        torch_dtype=torch.float16 if torch.backends.mps.is_available() else torch.float32,
        device_map="auto",
    )
    model.eval()

    generation_config = {
        "max_new_tokens": args.max_new_tokens,
        "temperature": args.temperature,
        "do_sample": args.temperature > 0,
    }

    output_path = Path(args.output)
    if output_path.exists():
        output_path.unlink()

    for prompt_record in tqdm(prompts, desc="Running prompts"):
        response = generate_response(
            model=model,
            tokenizer=tokenizer,
            prompt=prompt_record["prompt"],
            max_new_tokens=args.max_new_tokens,
            temperature=args.temperature,
        )
        append_jsonl(
            output_path,
            {
                **prompt_record,
                "model": args.model,
                "generation_config": generation_config,
                "response": response,
            },
        )


if __name__ == "__main__":
    main()
