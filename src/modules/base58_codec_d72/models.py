from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class Base58Stats:
    characters: int
    leading_zeros: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "base58_codec_d72"
    version: int = 1
