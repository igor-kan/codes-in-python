from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class QuadEstimate:
    value: float
    error_tol: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "simpson_adapt_py_d1224"
    version: int = 1
