from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _assign_literal(clauses, literal):
    reduced = []
    for clause in clauses:
        if literal in clause:
            continue
        if -literal in clause:
            remainder = tuple(item for item in clause if item != -literal)
            if not remainder:
                return None
            reduced.append(remainder)
        else:
            reduced.append(clause)
    return reduced


def _propagate(clauses, assignment):
    current = list(clauses)
    while True:
        unit = 0
        for clause in current:
            if not clause:
                return None
            if len(clause) == 1:
                unit = clause[0]
                break
        if unit == 0:
            return current
        assignment[abs(unit)] = unit > 0
        reduced = _assign_literal(current, unit)
        if reduced is None:
            return None
        current = reduced


def _dpll(clauses, assignment, stats):
    reduced = _propagate(clauses, assignment)
    if reduced is None:
        return None
    if not reduced:
        return assignment
    shortest = min(reduced, key=len)
    variable = abs(shortest[0])
    stats["decisions"] += 1
    for value in (True, False):
        literal = variable if value else -variable
        next_clauses = _assign_literal(reduced, literal)
        if next_clauses is None:
            continue
        next_assignment = dict(assignment)
        next_assignment[variable] = value
        result = _dpll(next_clauses, next_assignment, stats)
        if result is not None:
            return result
    return None


def solve_cnf(clauses, num_vars: int) -> SatResult:
    if not isinstance(num_vars, int) or num_vars <= 0:
        raise ValidationError("num_vars must be a positive integer")
    normalized = []
    for clause in clauses:
        items = []
        for literal in clause:
            if not isinstance(literal, int) or literal == 0:
                raise ValidationError("literals must be nonzero integers")
            if abs(literal) > num_vars:
                raise ValidationError("literal exceeds declared variable count")
            items.append(literal)
        if not items:
            return SatResult(False, {}, 0)
        normalized.append(tuple(items))
    stats = {"decisions": 0}
    found = _dpll(normalized, {}, stats)
    if found is None:
        return SatResult(False, {}, stats["decisions"])
    assignment = {var: bool(found.get(var, False)) for var in range(1, num_vars + 1)}
    return SatResult(True, assignment, stats["decisions"])


def is_satisfiable(clauses, num_vars: int) -> bool:
    return solve_cnf(clauses, num_vars).satisfiable
