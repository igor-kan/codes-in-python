from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class NecklaceResult:
    necklaces: int
    bracelets: int
    size: int
    colors: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "burnside_necklace_d70"
    version: int = 1
