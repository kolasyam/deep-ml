def trim_history(messages: list, max_tokens: int) -> list:

    # Step 1: Calculate system messages cost
    system_cost = 0

    for m in messages:
        if m["role"] == "system":
            system_cost += 4 + len(m["content"].split())

    # Step 2: Calculate remaining budget
    remaining = max_tokens - system_cost

    # Step 3: If system exceeds budget
    if remaining < 0:
        return [m for m in messages if m["role"] == "system"]

    # Step 4: Select recent non-system messages
    selected = set()
    used = 0

    for i in range(len(messages) - 1, -1, -1):

        m = messages[i]

        if m["role"] == "system":
            continue

        cost = 4 + len(m["content"].split())

        if used + cost > remaining:
            break

        selected.add(i)
        used += cost

    # Step 5: Remove leading assistant/tool messages
    for i in sorted(selected):

        if messages[i]["role"] == "user":
            break

        selected.remove(i)

    # Step 6: Return messages in original order
    return [
        m for i, m in enumerate(messages)
        if m["role"] == "system" or i in selected
    ]