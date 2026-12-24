from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class CacheMetrics:
    hits: int
    misses: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "lru_ordered_py_d1224"
    version: int = 1
