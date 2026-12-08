from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class KargerResult:
    cut: int
    trials: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "karger_min_cut_d66"
    version: int = 1
