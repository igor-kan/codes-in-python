from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class LucasLehmerResult:
    exponent: int
    mersenne: int
    iterations: int
    is_prime: bool

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "lucas_lehmer_mersenne_d73"
    version: int = 1
