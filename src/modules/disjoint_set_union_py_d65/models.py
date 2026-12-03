from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class UnionFindStats:
    elements: int
    components: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "disjoint_set_union_py_d65"
    version: int = 1
