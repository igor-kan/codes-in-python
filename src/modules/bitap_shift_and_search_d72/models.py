from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class BitapResult:
    positions: Tuple[int, ...]
    pattern_length: int
    text_length: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "bitap_shift_and_search_d72"
    version: int = 1
