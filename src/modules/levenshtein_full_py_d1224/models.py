from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class EditStats:
    distance: int
    len_a: int
    len_b: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "levenshtein_full_py_d1224"
    version: int = 1
