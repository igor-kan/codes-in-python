from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class LinearSolution:
    x: Tuple[float, ...]
    max_resid: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "gaussian_elim_py_d1224"
    version: int = 1
