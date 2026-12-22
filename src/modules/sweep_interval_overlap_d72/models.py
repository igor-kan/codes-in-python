from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class OverlapSummary:
    max_overlap: int
    peak_coordinate: Optional[float]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "sweep_interval_overlap_d72"
    version: int = 1
