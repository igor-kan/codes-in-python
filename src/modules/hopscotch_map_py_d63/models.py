from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class HopscotchStats:
    capacity: int
    size: int
    load: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "hopscotch_map_py_d63"
    version: int = 1
