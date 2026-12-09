from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class CrtResult:
    value: int
    modulus: int
    consistent: bool

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "chinese_remainder_d68"
    version: int = 1
