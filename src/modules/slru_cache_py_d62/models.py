from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SlruStats:
    capacity: int
    probation: int
    protected: int
    hits: int
    misses: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "slru_cache_py_d62"
    version: int = 1
