import numpy as np

def reshape_matrix(a: list[list[int | float]], new_shape: tuple[int, int]) -> list[list[int | float]]:
    rows, cols = new_shape

    # Calculate total elements
    total = 0
    for row in a:
        total += len(row)

    # Check whether reshaping is possible
    if total != rows * cols:
        return []

    result = []
    current_row = []
    
    # Traverse original matrix
    for row in a:
        for element in row:
            current_row.append(element)

            if len(current_row) == cols:
                result.append(current_row)
                current_row = []

    return result
