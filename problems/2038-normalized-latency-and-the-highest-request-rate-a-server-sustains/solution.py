def normalized_latency(requests):
    if not requests:
        return 0.0

    total_latency = 0

    for arrival, finish, output_len in requests:
        latency = finish - arrival
        normalized = latency / output_len
        total_latency += normalized

    mean_latency = total_latency / len(requests)

    return round(mean_latency, 4)


def max_sustainable_rate(traces, threshold):
    best_rate = None

    for rate, requests in traces.items():
        if not requests:
            continue

        total_normalized_latency = 0

        for arrival, finish, output_len in requests:
            latency = finish - arrival
            normalized = latency / output_len
            total_normalized_latency += normalized

        mean_latency = total_normalized_latency / len(requests)

        if mean_latency <= threshold:
            if best_rate is None or rate > best_rate:
                best_rate = rate

    return best_rate


def capacity_gain(traces_a, traces_b, threshold):
    rate_a = max_sustainable_rate(traces_a, threshold)
    rate_b = max_sustainable_rate(traces_b, threshold)

    if rate_a is None or rate_b is None:
        return None

    if rate_b == 0:
        return None

    return round(rate_a / rate_b, 2)