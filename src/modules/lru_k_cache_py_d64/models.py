from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class LRUKStats:
    capacity: int
    size: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "lru_k_cache_py_d64"
    version: int = 1
