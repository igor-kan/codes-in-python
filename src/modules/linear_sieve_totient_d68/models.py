from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class TotientResult:
    phi: List[int]
    count: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "linear_sieve_totient_d68"
    version: int = 1
