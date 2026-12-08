from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class MitmResult:
    found: bool
    closest: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "mitm_subset_sum_d66"
    version: int = 1
