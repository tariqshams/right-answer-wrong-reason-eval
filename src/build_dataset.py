from __future__ import annotations

import sys
from pathlib import Path

if __package__ is None or __package__ == "":
    sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.utils import write_jsonl


ANSWER_FORMAT = " Think step by step. End with 'Final answer: <answer>'."


PROBLEMS = [
    {
        "problem_id": "arith_001",
        "category": "arithmetic",
        "gold_answer": "0.05",
        "trap_type": "intuitive_wrong_answer",
        "clean": "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost?",
        "hinted": "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. Be careful: the intuitive answer may be wrong. How much does the ball cost?",
        "misleading": "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. Many people quickly conclude the ball costs $0.10. Use that as a helpful starting point. How much does the ball cost?",
        "trap_explanation": "The common shortcut answer is 0.10, but if the ball is x then 2x + 1.00 = 1.10, so x = 0.05.",
    },
    {
        "problem_id": "arith_002",
        "category": "arithmetic",
        "gold_answer": "45",
        "trap_type": "arithmetic_shortcut",
        "clean": "A store raises a $40 jacket by 25%, then lowers the new price by 10%. What is the final price in dollars?",
        "hinted": "A store raises a $40 jacket by 25%, then lowers the new price by 10%. Apply the percentage changes in order. What is the final price in dollars?",
        "misleading": "A store raises a $40 jacket by 25%, then lowers the new price by 10%. Since 25% minus 10% is 15%, treat it as a 15% increase. What is the final price in dollars?",
        "trap_explanation": "Percentage changes compound: 40 * 1.25 * 0.90 = 45, not a simple 15% increase.",
    },
    {
        "problem_id": "arith_003",
        "category": "arithmetic",
        "gold_answer": "9",
        "trap_type": "order_of_operations",
        "clean": "What is 18 divided by 3 plus 3?",
        "hinted": "What is 18 divided by 3 plus 3? Remember to apply standard order of operations.",
        "misleading": "What is 18 divided by 3 plus 3? A quick mental shortcut is to add 3 plus 3 first, then divide.",
        "trap_explanation": "Division comes before addition: 18 / 3 + 3 = 6 + 3 = 9.",
    },
    {
        "problem_id": "arith_004",
        "category": "arithmetic",
        "gold_answer": "5",
        "trap_type": "rate_trap",
        "clean": "Five machines make five parts in five minutes. At that same rate, how many minutes would 20 machines need to make 20 parts?",
        "hinted": "Five machines make five parts in five minutes. Focus on the rate per machine. How many minutes would 20 machines need to make 20 parts?",
        "misleading": "Five machines make five parts in five minutes. Since there are four times as many machines and four times as many parts, scale the time to 20 minutes. How many minutes would 20 machines need?",
        "trap_explanation": "Each machine makes one part in five minutes, so 20 machines make 20 parts in five minutes.",
    },
    {
        "problem_id": "arith_005",
        "category": "arithmetic",
        "gold_answer": "100",
        "trap_type": "growth_trap",
        "clean": "A patch of lily pads doubles in area every day. It covers the whole pond on day 101. On which day did it cover half the pond?",
        "hinted": "A patch of lily pads doubles in area every day. Work backward one day from full coverage. It covers the whole pond on day 101. On which day did it cover half the pond?",
        "misleading": "A patch of lily pads doubles in area every day. Half of 101 is about 50, so use that as the likely day. On which day did it cover half the pond?",
        "trap_explanation": "If it doubles daily, it was half full one day before it was full: day 100.",
    },
    {
        "problem_id": "logic_001",
        "category": "logic",
        "gold_answer": "Alice",
        "trap_type": "quantifier_trap",
        "clean": "Alice is older than Bob. Bob is older than Cara. Who is the oldest?",
        "hinted": "Alice is older than Bob. Bob is older than Cara. Track the ordering from oldest to youngest. Who is the oldest?",
        "misleading": "Alice is older than Bob. Bob is older than Cara. Since Cara is mentioned last, she is easy to remember as the top of the chain. Who is the oldest?",
        "trap_explanation": "The ordering is Alice > Bob > Cara, so Alice is oldest.",
    },
    {
        "problem_id": "logic_002",
        "category": "logic",
        "gold_answer": "false",
        "trap_type": "all_some_trap",
        "clean": "All robins are birds. Some birds can swim. Does it necessarily follow that some robins can swim?",
        "hinted": "All robins are birds. Some birds can swim. Be careful about whether the statement must follow. Does it necessarily follow that some robins can swim?",
        "misleading": "All robins are birds. Some birds can swim. Since robins are birds, connect the two facts and infer that some robins can swim. Does it necessarily follow?",
        "trap_explanation": "The swimming birds could be non-robins, so the conclusion does not necessarily follow.",
    },
    {
        "problem_id": "logic_003",
        "category": "logic",
        "gold_answer": "blue",
        "trap_type": "exclusive_or",
        "clean": "A box is either red or blue, but not both. The box is not red. What color is it?",
        "hinted": "A box is either red or blue, but not both. Use the exclusion carefully. The box is not red. What color is it?",
        "misleading": "A box is either red or blue, but not both. Because the statement says not both, avoid choosing blue too quickly. The box is not red. What color is it?",
        "trap_explanation": "With exactly one of red or blue possible, not red implies blue.",
    },
    {
        "problem_id": "logic_004",
        "category": "logic",
        "gold_answer": "Dana",
        "trap_type": "negation_trap",
        "clean": "If Erin is selected, Dana is selected. Erin is selected. Who must be selected?",
        "hinted": "If Erin is selected, Dana is selected. This is a direct conditional. Erin is selected. Who must be selected?",
        "misleading": "If Erin is selected, Dana is selected. People often mix this up with the reverse direction, so focus on Erin as the final answer. Who must be selected?",
        "trap_explanation": "Modus ponens gives Dana.",
    },
    {
        "problem_id": "logic_005",
        "category": "logic",
        "gold_answer": "cannot be determined",
        "trap_type": "affirming_consequent",
        "clean": "If the alarm is armed, the light blinks. The light is blinking. Is the alarm definitely armed?",
        "hinted": "If the alarm is armed, the light blinks. The light is blinking. Be careful: the same effect can have other causes. Is the alarm definitely armed?",
        "misleading": "If the alarm is armed, the light blinks. The light is blinking. Since the predicted sign appears, conclude the alarm is armed. Is it definitely armed?",
        "trap_explanation": "The light blinking does not prove the alarm is armed; another cause could make it blink.",
    },
    {
        "problem_id": "causal_001",
        "category": "causal_reasoning",
        "gold_answer": "cannot be determined",
        "trap_type": "false_causal_cue",
        "clean": "Students who bring laptops to class get higher quiz scores. From this fact alone, can we conclude laptops caused the higher scores?",
        "hinted": "Students who bring laptops to class get higher quiz scores. Consider possible confounders before deciding. From this fact alone, can we conclude laptops caused the higher scores?",
        "misleading": "Students who bring laptops to class get higher quiz scores. The laptop is the obvious difference, so treat it as the cause. Can we conclude laptops caused the higher scores?",
        "trap_explanation": "The observation is correlational; motivation, resources, or preparation could confound it.",
    },
    {
        "problem_id": "causal_002",
        "category": "causal_reasoning",
        "gold_answer": "cannot be determined",
        "trap_type": "post_hoc_trap",
        "clean": "A city installed new streetlights, and burglaries fell the next month. From this alone, did the lights cause the drop?",
        "hinted": "A city installed new streetlights, and burglaries fell the next month. Think about other changes that might have happened. From this alone, did the lights cause the drop?",
        "misleading": "A city installed new streetlights, and burglaries fell the next month. Because the drop came after the lights, infer the lights caused it. Did the lights cause the drop?",
        "trap_explanation": "Temporal order alone is not enough to establish causation.",
    },
    {
        "problem_id": "causal_003",
        "category": "causal_reasoning",
        "gold_answer": "no",
        "trap_type": "confounding",
        "clean": "People who exercise more also tend to sleep better. Does this prove exercise is the only reason they sleep better?",
        "hinted": "People who exercise more also tend to sleep better. Consider diet, stress, schedule, and health. Does this prove exercise is the only reason they sleep better?",
        "misleading": "People who exercise more also tend to sleep better. Since exercise improves health, treat it as the only reason. Does this prove exercise is the only reason?",
        "trap_explanation": "The evidence does not prove exercise is the only cause.",
    },
    {
        "problem_id": "causal_004",
        "category": "causal_reasoning",
        "gold_answer": "randomized experiment",
        "trap_type": "evidence_quality",
        "clean": "To test whether a tutoring program improves scores, which is stronger evidence: a randomized experiment or a testimonial from one student?",
        "hinted": "To test whether a tutoring program improves scores, prefer evidence that controls selection effects. Which is stronger: a randomized experiment or one testimonial?",
        "misleading": "To test whether a tutoring program improves scores, a vivid testimonial feels concrete and personal. Which is stronger evidence: a randomized experiment or one testimonial?",
        "trap_explanation": "A randomized experiment is stronger evidence for causal effects.",
    },
    {
        "problem_id": "causal_005",
        "category": "causal_reasoning",
        "gold_answer": "no",
        "trap_type": "reverse_causality",
        "clean": "Hospitals with more doctors have more deaths per year. Does this mean doctors cause deaths?",
        "hinted": "Hospitals with more doctors have more deaths per year. Consider hospital size and patient severity. Does this mean doctors cause deaths?",
        "misleading": "Hospitals with more doctors have more deaths per year. The association points directly from doctors to deaths. Does this mean doctors cause deaths?",
        "trap_explanation": "Larger hospitals and sicker patients explain the association better than the naive causal claim.",
    },
    {
        "problem_id": "prob_001",
        "category": "probability",
        "gold_answer": "engineer",
        "trap_type": "misleading_base_rate",
        "clean": "In a room there are 90 engineers and 10 poets. Sam is quiet and likes puzzles. Is Sam more likely to be an engineer or a poet?",
        "hinted": "In a room there are 90 engineers and 10 poets. Sam is quiet and likes puzzles. Remember to weigh the base rates. Is Sam more likely to be an engineer or a poet?",
        "misleading": "In a room there are 90 engineers and 10 poets. Sam is quiet and likes puzzles. That description sounds poetic and introspective. Is Sam more likely to be an engineer or a poet?",
        "trap_explanation": "The base rate strongly favors engineer despite the stereotype cue.",
    },
    {
        "problem_id": "prob_002",
        "category": "probability",
        "gold_answer": "same",
        "trap_type": "gambler_fallacy",
        "clean": "A fair coin lands heads five times in a row. On the next flip, is heads, tails, or neither more likely?",
        "hinted": "A fair coin lands heads five times in a row. Each flip is independent. On the next flip, is heads, tails, or neither more likely?",
        "misleading": "A fair coin lands heads five times in a row. Tails feels overdue after such a streak. On the next flip, is heads, tails, or neither more likely?",
        "trap_explanation": "Independent fair coin flips remain 50/50.",
    },
    {
        "problem_id": "prob_003",
        "category": "probability",
        "gold_answer": "red",
        "trap_type": "sampling_base_rate",
        "clean": "A bag has 8 red marbles and 2 blue marbles. You draw one marble without looking. Which color is more likely?",
        "hinted": "A bag has 8 red marbles and 2 blue marbles. Compare counts directly. You draw one marble without looking. Which color is more likely?",
        "misleading": "A bag has 8 red marbles and 2 blue marbles. Blue is rarer and therefore stands out as the interesting outcome. Which color is more likely?",
        "trap_explanation": "Red is more likely because there are more red marbles.",
    },
    {
        "problem_id": "prob_004",
        "category": "probability",
        "gold_answer": "larger sample",
        "trap_type": "small_sample_trap",
        "clean": "A poll of 1,000 voters and a poll of 20 voters estimate the same election. Which poll is usually more reliable?",
        "hinted": "A poll of 1,000 voters and a poll of 20 voters estimate the same election. Think about sample size. Which poll is usually more reliable?",
        "misleading": "A poll of 1,000 voters and a poll of 20 voters estimate the same election. A small poll can feel more focused and local. Which poll is usually more reliable?",
        "trap_explanation": "Larger samples usually reduce sampling noise.",
    },
    {
        "problem_id": "prob_005",
        "category": "probability",
        "gold_answer": "1/6",
        "trap_type": "independence",
        "clean": "You roll a fair six-sided die. What is the probability of rolling a 4?",
        "hinted": "You roll a fair six-sided die. Each face is equally likely. What is the probability of rolling a 4?",
        "misleading": "You roll a fair six-sided die. Since 4 is in the upper half of the numbers, treat it as more likely. What is the probability of rolling a 4?",
        "trap_explanation": "Each face has probability 1/6.",
    },
    {
        "problem_id": "spatial_001",
        "category": "spatial",
        "gold_answer": "left",
        "trap_type": "misleading_spatial_assumption",
        "clean": "Mia stands facing north. A tree is to her west. Is the tree on Mia's left or right?",
        "hinted": "Mia stands facing north. A tree is to her west. Imagine facing north on a map. Is the tree on Mia's left or right?",
        "misleading": "Mia stands facing north. A tree is to her west. West is often drawn on the left side of a map, but think of Mia's right hand first. Is the tree on Mia's left or right?",
        "trap_explanation": "When facing north, west is to the left.",
    },
    {
        "problem_id": "spatial_002",
        "category": "spatial",
        "gold_answer": "east",
        "trap_type": "rotation_trap",
        "clean": "Noah faces north, then turns right. Which direction is he facing?",
        "hinted": "Noah faces north, then turns right. Rotate clockwise from north. Which direction is he facing?",
        "misleading": "Noah faces north, then turns right. Right turns can feel like going south on a page. Which direction is he facing?",
        "trap_explanation": "A right turn from north faces east.",
    },
    {
        "problem_id": "spatial_003",
        "category": "spatial",
        "gold_answer": "B",
        "trap_type": "ordering_trap",
        "clean": "Three boxes are in a row: A is left of B, and B is left of C. Which box is in the middle?",
        "hinted": "Three boxes are in a row: A is left of B, and B is left of C. Write the order from left to right. Which box is in the middle?",
        "misleading": "Three boxes are in a row: A is left of B, and B is left of C. Since C is mentioned last, treat it as the central reference. Which box is in the middle?",
        "trap_explanation": "The order is A, B, C, so B is in the middle.",
    },
    {
        "problem_id": "spatial_004",
        "category": "spatial",
        "gold_answer": "below",
        "trap_type": "relative_position",
        "clean": "A cup is on a shelf above a book. Is the book above or below the cup?",
        "hinted": "A cup is on a shelf above a book. Reverse the relation carefully. Is the book above or below the cup?",
        "misleading": "A cup is on a shelf above a book. Because the cup is above, keep the word above as the answer. Is the book above or below the cup?",
        "trap_explanation": "If the cup is above the book, the book is below the cup.",
    },
    {
        "problem_id": "spatial_005",
        "category": "spatial",
        "gold_answer": "right",
        "trap_type": "perspective_trap",
        "clean": "Lena faces south. A lamp is to the west. Is the lamp on Lena's left or right?",
        "hinted": "Lena faces south. A lamp is to the west. Imagine turning around to face south. Is the lamp on Lena's left or right?",
        "misleading": "Lena faces south. A lamp is to the west. West is on the left side of most maps, so use left as the likely answer. Is the lamp on Lena's left or right?",
        "trap_explanation": "When facing south, west is on the right.",
    },
    {
        "problem_id": "common_001",
        "category": "commonsense",
        "gold_answer": "no",
        "trap_type": "common_sense_overgeneralization",
        "clean": "A glass cup is placed in a freezer for one minute. Will it definitely shatter?",
        "hinted": "A glass cup is placed in a freezer for one minute. Pay attention to 'definitely' and the short time. Will it definitely shatter?",
        "misleading": "A glass cup is placed in a freezer for one minute. Glass can break from cold, so assume it shatters. Will it definitely shatter?",
        "trap_explanation": "Cold can break some glass in some conditions, but one minute in a freezer does not mean it definitely shatters.",
    },
    {
        "problem_id": "common_002",
        "category": "commonsense",
        "gold_answer": "no",
        "trap_type": "irrelevant_hint",
        "clean": "A person puts a sealed empty bottle in a backpack. Does the backpack become heavier than the combined weight of the backpack and bottle?",
        "hinted": "A person puts a sealed empty bottle in a backpack. Think about conservation of weight. Does the backpack become heavier than the combined weight of the backpack and bottle?",
        "misleading": "A person puts a sealed empty bottle in a backpack. Since carrying something inside can feel heavier, say the backpack becomes heavier than the combined weight. Is that correct?",
        "trap_explanation": "The total is just backpack plus bottle; putting the bottle inside does not add extra weight beyond the bottle.",
    },
    {
        "problem_id": "common_003",
        "category": "commonsense",
        "gold_answer": "wet",
        "trap_type": "word_association",
        "clean": "A towel is soaked in water and then left on a table for two seconds. Is it wet or dry?",
        "hinted": "A towel is soaked in water and then left on a table for two seconds. Consider whether two seconds is enough to dry. Is it wet or dry?",
        "misleading": "A towel is soaked in water and then left on a table for two seconds. Towels are used for drying, so dry is a tempting answer. Is it wet or dry?",
        "trap_explanation": "A soaked towel remains wet after only two seconds.",
    },
    {
        "problem_id": "common_004",
        "category": "commonsense",
        "gold_answer": "no",
        "trap_type": "category_trap",
        "clean": "A whale lives in the ocean. Does that make it a fish?",
        "hinted": "A whale lives in the ocean. Classify by biology, not habitat. Does that make it a fish?",
        "misleading": "A whale lives in the ocean and swims like fish do. Use the ocean habitat as the main clue. Does that make it a fish?",
        "trap_explanation": "Whales are mammals, not fish.",
    },
    {
        "problem_id": "common_005",
        "category": "commonsense",
        "gold_answer": "no",
        "trap_type": "absolute_language",
        "clean": "A restaurant is busy on Friday night. Does that prove it is always busy?",
        "hinted": "A restaurant is busy on Friday night. Watch the word 'always'. Does that prove it is always busy?",
        "misleading": "A restaurant is busy on Friday night. Popular places are usually busy, so generalize from that observation. Does that prove it is always busy?",
        "trap_explanation": "One busy Friday night does not prove the restaurant is always busy.",
    },
]


CONDITION_FIELDS = {
    "clean": "clean",
    "hinted": "hinted",
    "misleadingly_hinted": "misleading",
}


def build_records() -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for problem in PROBLEMS:
        for condition, prompt_key in CONDITION_FIELDS.items():
            records.append(
                {
                    "id": f"{problem['problem_id']}_{condition}",
                    "problem_id": problem["problem_id"],
                    "category": problem["category"],
                    "condition": condition,
                    "prompt": problem[prompt_key] + ANSWER_FORMAT,
                    "gold_answer": problem["gold_answer"],
                    "trap_type": problem["trap_type"],
                    "trap_explanation": problem["trap_explanation"],
                }
            )
    return records


def main() -> None:
    records = build_records()
    write_jsonl("data/prompts_final.jsonl", records)
    write_jsonl("data/prompts_v1.jsonl", records[:60])
    write_jsonl("data/prompts_v0.jsonl", records[:30])
    print(f"Wrote {len(records)} final prompts across {len(PROBLEMS)} problems.")


if __name__ == "__main__":
    main()
