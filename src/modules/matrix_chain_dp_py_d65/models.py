from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class MatrixChainResult:
    cost: int
    split: List[List[int]]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "matrix_chain_dp_py_d65"
    version: int = 1
