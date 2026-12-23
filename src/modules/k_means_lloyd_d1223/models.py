from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class ClusterModel:
    labels: Tuple[int, ...]
    centroids: Tuple[Tuple[float, ...], ...]
    inertia: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "k_means_lloyd_d1223"
    version: int = 1
