from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class DsuReport:
    components: int
    total_nodes: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "union_find_py_d1224"
    version: int = 1
