from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class TDigestSummary:
    count: int
    centroids: int
    minimum: float
    maximum: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "t_digest_py_d62"
    version: int = 1
