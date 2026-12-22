from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _lu_require_matrix(matrix: List[List[float]]) -> List[List[float]]:
    if not isinstance(matrix, (list, tuple)) or not matrix:
        raise ValidationError("matrix must be a non-empty sequence of rows")
    size = len(matrix)
    rows: List[List[float]] = []
    for row in matrix:
        if not isinstance(row, (list, tuple)) or len(row) != size:
            raise ValidationError("matrix must be square with equal row lengths")
        converted: List[float] = []
        for item in row:
            if isinstance(item, bool) or not isinstance(item, (int, float)):
                raise ValidationError("matrix entries must be real numbers")
            value = float(item)
            if not math.isfinite(value):
                raise ValidationError("matrix entries must be finite")
            converted.append(value)
        rows.append(converted)
    return rows


def _lu_require_vector(vector: List[float], size: int) -> List[float]:
    if not isinstance(vector, (list, tuple)) or len(vector) != size:
        raise ValidationError("rhs must match matrix dimension")
    result: List[float] = []
    for item in vector:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise ValidationError("rhs entries must be real numbers")
        value = float(item)
        if not math.isfinite(value):
            raise ValidationError("rhs entries must be finite")
        result.append(value)
    return result


def lu_decompose(matrix: List[List[float]]) -> LuDecomposition:
    rows = _lu_require_matrix(matrix)
    size = len(rows)
    working = [row[:] for row in rows]
    permutation = list(range(size))
    swaps = 0
    for column in range(size):
        pivot = max(range(column, size), key=lambda r: abs(working[r][column]))
        if working[pivot][column] == 0.0:
            continue
        if pivot != column:
            working[column], working[pivot] = working[pivot], working[column]
            permutation[column], permutation[pivot] = permutation[pivot], permutation[column]
            swaps += 1
        pivot_value = working[column][column]
        for row_index in range(column + 1, size):
            factor = working[row_index][column] / pivot_value
            working[row_index][column] = factor
            for col_index in range(column + 1, size):
                working[row_index][col_index] -= factor * working[column][col_index]
    lower_rows: List[Tuple[float, ...]] = []
    upper_rows: List[Tuple[float, ...]] = []
    for row_index in range(size):
        lower_row: List[float] = []
        upper_row: List[float] = []
        for col_index in range(size):
            if row_index > col_index:
                lower_row.append(working[row_index][col_index])
                upper_row.append(0.0)
            elif row_index == col_index:
                lower_row.append(1.0)
                upper_row.append(working[row_index][col_index])
            else:
                lower_row.append(0.0)
                upper_row.append(working[row_index][col_index])
        lower_rows.append(tuple(lower_row))
        upper_rows.append(tuple(upper_row))
    return LuDecomposition(
        lower=tuple(lower_rows),
        upper=tuple(upper_rows),
        permutation=tuple(permutation),
        swap_count=swaps,
    )


def lu_determinant(matrix: List[List[float]]) -> float:
    decomposition = lu_decompose(matrix)
    result = 1.0
    for index, row in enumerate(decomposition.upper):
        result *= row[index]
    if decomposition.swap_count % 2 == 1:
        result = -result
    return result


def lu_solve(matrix: List[List[float]], rhs: List[float]) -> Tuple[float, ...]:
    decomposition = lu_decompose(matrix)
    size = len(decomposition.permutation)
    vector = _lu_require_vector(rhs, size)
    y = [vector[decomposition.permutation[index]] for index in range(size)]
    for row_index in range(size):
        for col_index in range(row_index):
            y[row_index] -= decomposition.lower[row_index][col_index] * y[col_index]
    solution = [0.0] * size
    for row_index in range(size - 1, -1, -1):
        pivot = decomposition.upper[row_index][row_index]
        if pivot == 0.0:
            raise ValidationError("matrix is singular")
        acc = y[row_index]
        for col_index in range(row_index + 1, size):
            acc -= decomposition.upper[row_index][col_index] * solution[col_index]
        solution[row_index] = acc / pivot
    return tuple(solution)
