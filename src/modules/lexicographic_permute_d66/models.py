from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class PermutationStep:
    is_last: bool
    values: List[int]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "lexicographic_permute_d66"
    version: int = 1
