
def rater_quality(rater1, rater2, picked_first):
    """Score inter-annotator kappa and pairwise judge position bias."""

    n = len(rater1)
    m = len(picked_first)

    # 1. Calculate observed agreement
    agreement_count = 0

    for i in range(n):
        if rater1[i] == rater2[i]:
            agreement_count += 1

    po = agreement_count / n

    # 2. Calculate expected agreement
    classes = set(rater1) | set(rater2)

    pe = 0

    for k in classes:
        count1 = rater1.count(k)
        count2 = rater2.count(k)

        p1 = count1 / n
        p2 = count2 / n

        pe += p1 * p2

    # 3. Calculate Cohen's Kappa
    if pe == 1:
        kappa = 1.0 if po == 1 else 0.0
    else:
        kappa = (po - pe) / (1 - pe)

    # 4. Calculate first-position selection probability
    first_count = 0

    for value in picked_first:
        if value == 1:
            first_count += 1

    p_first = first_count / m

    # 5. Calculate position bias
    position_bias = p_first - 0.5

    return {
        "percent_agreement": round(po, 4),
        "cohens_kappa": round(kappa, 4),
        "p_first": round(p_first, 4),
        "position_bias": round(position_bias, 4)
    }
