from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class Crc32Result:
    checksum: int
    hex_digest: str

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "crc32_ieee_table_d72"
    version: int = 1
