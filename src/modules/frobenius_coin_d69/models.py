from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class FrobeniusResult:
    frobenius: int
    conductor: int
    residues: List[int]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "frobenius_coin_d69"
    version: int = 1
