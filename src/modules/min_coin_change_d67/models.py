from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class CoinChangeResult:
    coins: int
    combination: List[int]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "min_coin_change_d67"
    version: int = 1
