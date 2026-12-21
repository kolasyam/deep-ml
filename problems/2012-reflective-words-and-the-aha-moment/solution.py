
import re

# ---- Provided reflective words ----
REFLECTIVE = [
    "wait", "mistake", "however", "but", "retry",
    "error", "verify", "wrong", "evaluate", "check"
]


def reflective_counts(text):
    """Whole-word, case-insensitive count of each REFLECTIVE word."""

    counts = {}

    for word in REFLECTIVE:
        pattern = r"\b" + re.escape(word) + r"\b"

        matches = re.findall(pattern, text, flags=re.IGNORECASE)

        counts[word] = len(matches)

    return counts


def rate_per_1k(texts, word=None):
    """Reflective words (or just `word`) per 1,000 words."""

    total_words = 0
    total_reflective = 0

    for text in texts:

        # Count all words using the specified word definition
        words = re.findall(r"[A-Za-z']+", text)
        total_words += len(words)

        # Count reflective words
        counts = reflective_counts(text)

        if word is None:
            total_reflective += sum(counts.values())
        else:
            total_reflective += counts.get(word.lower(), 0)

    if total_words == 0:
        return 0.0

    rate = (total_reflective / total_words) * 1000

    return round(rate, 2)


def aha_step(checkpoints, threshold):
    """First step whose 'wait' rate per 1,000 words is >= threshold."""

    for step, texts in checkpoints:

        wait_rate = rate_per_1k(texts, word="wait")

        if wait_rate >= threshold:
            return step

    return None
