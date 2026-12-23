from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class Congruence:
    rem: int
    mod: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "chinese_rem_py_d1223"
    version: int = 1
