from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class PackBitsStats:
    encoded_bytes: int
    decoded_bytes: int
    control_codes: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "packbits_rle_codec_d73"
    version: int = 1
