from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class EggResult:
    trials: int
    capacity: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "egg_dropping_dp_d69"
    version: int = 1
