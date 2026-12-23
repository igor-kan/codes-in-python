from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass
class PyAcNode:
    edges: Dict[str, int]
    fail: int = 0
    hits: int = 0

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "aho_corasick_py_d1223"
    version: int = 1
