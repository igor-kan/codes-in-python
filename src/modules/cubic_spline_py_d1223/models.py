from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class CubicSpline:
    xs: Tuple[float, ...]
    a: Tuple[float, ...]
    b: Tuple[float, ...]
    c: Tuple[float, ...]
    d: Tuple[float, ...]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "cubic_spline_py_d1223"
    version: int = 1
