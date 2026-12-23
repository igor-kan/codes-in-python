from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _packbits_require_bytes(data, label: str) -> bytes:
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValidationError(f"{label} must be a bytes-like object")
    return bytes(data)


def packbits_encode(data: bytes) -> bytes:
    raw = _packbits_require_bytes(data, "data")
    out = bytearray()
    index = 0
    length = len(raw)
    while index < length:
        run = 1
        while index + run < length and raw[index + run] == raw[index] and run < 128:
            run += 1
        if run >= 3:
            out.append(257 - run)
            out.append(raw[index])
            index += run
            continue
        start = index
        index += run
        while index < length and index - start < 128:
            if (
                index + 2 < length
                and raw[index] == raw[index + 1]
                and raw[index + 1] == raw[index + 2]
            ):
                break
            index += 1
        count = index - start
        out.append(count - 1)
        out.extend(raw[start:index])
    return bytes(out)


def packbits_decode(data: bytes) -> bytes:
    raw = _packbits_require_bytes(data, "data")
    out = bytearray()
    index = 0
    length = len(raw)
    while index < length:
        header = raw[index]
        index += 1
        if header < 128:
            count = header + 1
            if index + count > length:
                raise ValidationError("truncated PackBits literal run")
            out.extend(raw[index:index + count])
            index += count
        elif header > 128:
            count = 257 - header
            if index >= length:
                raise ValidationError("truncated PackBits repeated run")
            out.extend([raw[index]] * count)
            index += 1
    return bytes(out)


def packbits_stats(encoded: bytes) -> PackBitsStats:
    raw = _packbits_require_bytes(encoded, "encoded")
    decoded = packbits_decode(raw)
    control_codes = 0
    index = 0
    while index < len(raw):
        header = raw[index]
        control_codes += 1
        index += 1
        if header < 128:
            index += header + 1
        elif header > 128:
            index += 1
    return PackBitsStats(
        encoded_bytes=len(raw),
        decoded_bytes=len(decoded),
        control_codes=control_codes,
    )
