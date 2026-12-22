
import math

def kv_memory_breakdown(requests, policy, max_len=2048, block_size=16):
    total_used = 0
    total_reserved = 0
    total_internal = 0
    total_allocated = 0

    for prompt_len, cached_out, output_len in requests:

        # Current and final token counts
        current = prompt_len + cached_out
        final = prompt_len + output_len

        # Determine allocated slots based on policy
        if policy == "max":
            allocated = max_len

        elif policy == "pow2":
            if output_len == 0:
                rounded_output = 0
            else:
                rounded_output = 2 ** math.ceil(math.log2(output_len))

            allocated = min(max_len, prompt_len + rounded_output)

        elif policy == "oracle":
            allocated = final

        elif policy == "paged":
            blocks = math.ceil(current / block_size)
            allocated = blocks * block_size

        else:
            raise ValueError("Invalid allocation policy")

        # Calculate memory categories
        future = min(allocated, final)

        used = current
        reserved = future - current
        internal = allocated - future

        # Add this request's values to the totals
        total_used += used
        total_reserved += reserved
        total_internal += internal
        total_allocated += allocated

    # Calculate effective memory utilization
    effective = (
        round(total_used / total_allocated, 4)
        if total_allocated > 0
        else 0.0
    )

    return {
        "used": total_used,
        "reserved": total_reserved,
        "internal": total_internal,
        "allocated": total_allocated,
        "effective": effective
    }
