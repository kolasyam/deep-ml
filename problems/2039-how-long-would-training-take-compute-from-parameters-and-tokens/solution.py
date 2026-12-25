import math


def training_compute(n_params, n_tokens, ops_per_second):

    # Calculate total FLOPs
    C = 6 * n_params * n_tokens

    # Calculate training time in seconds
    seconds = C / ops_per_second

    # Convert seconds into years
    years = seconds / (365.25 * 24 * 3600)

    return {
        "flops": float(f"{C:.4g}"),
        "log10_flops": round(math.log10(C), 3),
        "years": float(f"{years:.4g}")
    }


def tokens_in_budget(n_params, ops_per_second, years):

    # Convert years into seconds
    seconds = years * 365.25 * 24 * 3600

    # Calculate total available compute
    C = ops_per_second * seconds

    # Calculate number of tokens
    D = C / (6 * n_params)

    return float(f"{D:.4g}")