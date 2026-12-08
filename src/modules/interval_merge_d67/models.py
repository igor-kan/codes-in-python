from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class MergeResult:
    intervals: List[Tuple[int, int]]
    merged_count: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "interval_merge_d67"
    version: int = 1
