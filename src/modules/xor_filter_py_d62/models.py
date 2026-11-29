from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class XorFilterStats:
    keys: int
    slots: int
    seed: int
    attempts: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "xor_filter_py_d62"
    version: int = 1
