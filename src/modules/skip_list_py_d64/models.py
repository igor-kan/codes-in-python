from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SkipStats:
    size: int
    level: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "skip_list_py_d64"
    version: int = 1
