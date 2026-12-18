from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class KaprekarResult:
    value: int
    steps: int
    path: Tuple[int, ...]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "kaprekar_routine_d71"
    version: int = 1
