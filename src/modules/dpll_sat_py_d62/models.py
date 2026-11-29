from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SatResult:
    satisfiable: bool
    assignment: Dict[int, bool]
    decisions: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "dpll_sat_py_d62"
    version: int = 1
