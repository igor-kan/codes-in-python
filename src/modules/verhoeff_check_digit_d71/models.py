from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class VerhoeffResult:
    valid: bool
    expected_check_digit: int
    length: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "verhoeff_check_digit_d71"
    version: int = 1
