from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class FactorStats:
    value: int
    distinct: int
    total: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "pollard_rho_factor_py_d64"
    version: int = 1
