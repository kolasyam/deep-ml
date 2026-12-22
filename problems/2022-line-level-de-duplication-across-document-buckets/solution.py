
from collections import Counter

def dedup_lines(docs, bucket_size, max_count=6):
    cleaned_docs = []
    removed = 0

    # Process documents bucket by bucket
    for start in range(0, len(docs), bucket_size):
        bucket = docs[start:start + bucket_size]

        # Count line occurrences inside this bucket
        line_counts = Counter()
        split_docs = []

        for doc in bucket:
            lines = doc.split("\n")
            split_docs.append(lines)

            for line in lines:
                normalized = line.strip()

                if normalized != "":
                    line_counts[normalized] += 1

        # Identify lines that appear more than max_count times
        repeated_lines = set()

        for line, count in line_counts.items():
            if count > max_count:
                repeated_lines.add(line)

        # Remove repeated lines while preserving original lines
        for lines in split_docs:
            kept_lines = []

            for line in lines:
                normalized = line.strip()

                if normalized != "" and normalized in repeated_lines:
                    removed += 1
                else:
                    kept_lines.append(line)

            cleaned_docs.append("\n".join(kept_lines))

    return cleaned_docs, removed
