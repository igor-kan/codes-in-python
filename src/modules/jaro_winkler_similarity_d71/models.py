from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class JaroWinklerResult:
    jaro: float
    winkler: float
    prefix: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "jaro_winkler_similarity_d71"
    version: int = 1
