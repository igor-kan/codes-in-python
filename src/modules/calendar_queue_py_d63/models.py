from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class CalendarStats:
    buckets: int
    width: int
    size: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "calendar_queue_py_d63"
    version: int = 1
