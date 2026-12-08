from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class LcSubstrResult:
    length: int
    text: str

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "longest_common_substring_d67"
    version: int = 1
