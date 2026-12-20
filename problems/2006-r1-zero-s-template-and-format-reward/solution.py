import re

# ---- provided: the R1-Zero training template
TEMPLATE = (
    "A conversation between User and Assistant. The user asks a question, and the Assistant solves it. "
    "The assistant first thinks about the reasoning process in the mind and then provides the user with the answer. "
    "The reasoning process and answer are enclosed within <think> </think> and <answer> </answer> tags, respectively, "
    "i.e., <think> reasoning process here </think> <answer> answer here </answer>. User: {prompt}. Assistant:"
)
# ---- end provided


def build_prompt(question):
    """The template with the question filled in."""
    return TEMPLATE.format(prompt=question)


def format_reward(response):
    """
    Return 1.0 if response follows the required format:
    <think>...</think> <answer>...</answer>

    Both sections must be non-empty.
    Each tag must appear exactly once.
    Only whitespace is allowed outside the two sections.
    Otherwise, return 0.0.
    """

    # Check that each tag appears exactly once
    tags = ["<think>", "</think>", "<answer>", "</answer>"]

    for tag in tags:
        if response.count(tag) != 1:
            return 0.0

    # Match the complete response structure
    pattern = r"\s*<think>\s*(.*?)\s*</think>\s*<answer>\s*(.*?)\s*</answer>\s*"

    match = re.fullmatch(pattern, response, flags=re.DOTALL)

    # Check whether the structure is valid
    if match is None:
        return 0.0

    # Check whether both sections contain actual content
    reasoning = match.group(1)
    answer = match.group(2)

    if not reasoning.strip() or not answer.strip():
        return 0.0

    return 1.0