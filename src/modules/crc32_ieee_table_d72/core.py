from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _build_crc32_table() -> List[int]:
    table: List[int] = []
    for byte in range(256):
        crc = byte
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0xEDB88320
            else:
                crc >>= 1
        table.append(crc)
    return table


_CRC32_TABLE: List[int] = _build_crc32_table()


def crc32_checksum(data: bytes) -> Crc32Result:
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValidationError("data must be a bytes-like object")
    state = 0xFFFFFFFF
    for byte in bytes(data):
        state = (state >> 8) ^ _CRC32_TABLE[(state ^ byte) & 0xFF]
    value = state ^ 0xFFFFFFFF
    return Crc32Result(checksum=value, hex_digest=f"{value:08x}")
