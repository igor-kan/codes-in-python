from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class EliasFanoStats:
    length: int
    low_bits: int
    bits: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "elias_fano_py_d63"
    version: int = 1
