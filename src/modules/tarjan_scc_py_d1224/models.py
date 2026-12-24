from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SccPartition:
    count: int
    comp_id: Tuple[int, ...]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "tarjan_scc_py_d1224"
    version: int = 1
