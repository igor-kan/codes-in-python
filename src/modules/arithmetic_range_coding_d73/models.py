from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class ArithmeticStats:
    input_bytes: int
    encoded_bytes: int
    distinct_bytes: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "arithmetic_range_coding_d73"
    version: int = 1
