from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class PolyProduct:
    coeffs: Tuple[int, ...]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "fft_cooley_tukey_d1223"
    version: int = 1
