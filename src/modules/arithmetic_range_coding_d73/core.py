from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

import bisect

_MAX_ARITH_TOTAL = 1 << 24
_ARITH_MASK = 0xFFFFFFFF
_ARITH_HALF = 1 << 31
_ARITH_QUARTER = 1 << 30
_ARITH_THREE_QUARTERS = 3 << 30


def _arith_require_bytes(data, label: str) -> bytes:
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValidationError(f"{label} must be a bytes-like object")
    return bytes(data)


def _arith_frequencies(data: bytes) -> Tuple[List[int], List[int], int]:
    counts = [0] * 257
    for byte in data:
        counts[byte] += 1
    counts[256] = 1
    total = sum(counts)
    if total > _MAX_ARITH_TOTAL:
        raise ValidationError("input exceeds arithmetic coder frequency limit")
    cumulative = [0] * 258
    for symbol in range(257):
        cumulative[symbol + 1] = cumulative[symbol] + counts[symbol]
    return counts, cumulative, total


def arith_encode(data: bytes) -> bytes:
    raw = _arith_require_bytes(data, "data")
    counts, cumulative, total = _arith_frequencies(raw)
    entries = [
        (symbol, counts[symbol])
        for symbol in range(257)
        if counts[symbol] > 0
    ]
    payload = bytearray()
    payload.extend(len(entries).to_bytes(2, "big"))
    payload.extend(len(raw).to_bytes(4, "big"))
    for symbol, count in entries:
        payload.extend(symbol.to_bytes(2, "big"))
        payload.extend(count.to_bytes(4, "big"))
    low = 0
    high = _ARITH_MASK
    pending = 0
    bits: List[int] = []
    symbols = list(raw)
    symbols.append(256)
    for symbol in symbols:
        span = high - low + 1
        high = low + (span * cumulative[symbol + 1]) // total - 1
        low = low + (span * cumulative[symbol]) // total
        while True:
            if high < _ARITH_HALF:
                bits.append(0)
                if pending:
                    bits.extend([1] * pending)
                    pending = 0
            elif low >= _ARITH_HALF:
                bits.append(1)
                if pending:
                    bits.extend([0] * pending)
                    pending = 0
                low -= _ARITH_HALF
                high -= _ARITH_HALF
            elif low >= _ARITH_QUARTER and high < _ARITH_THREE_QUARTERS:
                pending += 1
                low -= _ARITH_QUARTER
                high -= _ARITH_QUARTER
            else:
                break
            low = low * 2
            high = high * 2 + 1
    pending += 1
    if low < _ARITH_QUARTER:
        bits.append(0)
        if pending:
            bits.extend([1] * pending)
    else:
        bits.append(1)
        if pending:
            bits.extend([0] * pending)
    for offset in range(0, len(bits), 8):
        value = 0
        for position in range(8):
            bit_index = offset + position
            bit = bits[bit_index] if bit_index < len(bits) else 0
            value = (value << 1) | bit
        payload.append(value)
    return bytes(payload)


class _ArithBitReader:
    def __init__(self, data: bytes) -> None:
        self.data = data
        self.position = 0
        self.limit = len(data) * 8

    def read_bit(self) -> int:
        if self.position >= self.limit:
            return 0
        byte = self.data[self.position >> 3]
        bit = (byte >> (7 - (self.position & 7))) & 1
        self.position += 1
        return bit


def _arith_parse_header(payload: bytes) -> Tuple[List[int], int, int, int]:
    if len(payload) < 6:
        raise ValidationError("truncated arithmetic header")
    entry_count = int.from_bytes(payload[0:2], "big")
    expected_length = int.from_bytes(payload[2:6], "big")
    if entry_count == 0 or entry_count > 257:
        raise ValidationError("invalid arithmetic header entry count")
    header_size = 6 + entry_count * 6
    if len(payload) < header_size:
        raise ValidationError("truncated arithmetic header entries")
    counts = [0] * 257
    offset = 6
    for _ in range(entry_count):
        symbol = int.from_bytes(payload[offset:offset + 2], "big")
        count = int.from_bytes(payload[offset + 2:offset + 6], "big")
        offset += 6
        if symbol > 256:
            raise ValidationError("arithmetic symbol index out of range")
        if count == 0:
            raise ValidationError("arithmetic symbol count must be positive")
        if counts[symbol] != 0:
            raise ValidationError("duplicate arithmetic symbol entry")
        counts[symbol] = count
    if counts[256] == 0:
        raise ValidationError("arithmetic stream missing end marker")
    total = sum(counts)
    if total > _MAX_ARITH_TOTAL:
        raise ValidationError("arithmetic frequency total exceeds limit")
    if total != expected_length + 1:
        raise ValidationError("inconsistent arithmetic frequency total")
    cumulative = [0] * 258
    for symbol in range(257):
        cumulative[symbol + 1] = cumulative[symbol] + counts[symbol]
    return cumulative, total, expected_length, header_size


def arith_decode(encoded: bytes) -> bytes:
    payload = _arith_require_bytes(encoded, "encoded")
    cumulative, total, expected_length, header_size = _arith_parse_header(payload)
    reader = _ArithBitReader(payload[header_size:])
    low = 0
    high = _ARITH_MASK
    code = 0
    for _ in range(32):
        code = (code << 1) | reader.read_bit()

    def next_symbol() -> int:
        nonlocal low, high, code
        span = high - low + 1
        scaled = ((code - low + 1) * total - 1) // span
        if scaled < 0 or scaled >= total:
            raise ValidationError("arithmetic code out of range")
        symbol = bisect.bisect_right(cumulative, scaled) - 1
        if symbol < 0 or symbol > 256:
            raise ValidationError("arithmetic symbol lookup failed")
        high = low + (span * cumulative[symbol + 1]) // total - 1
        low = low + (span * cumulative[symbol]) // total
        while True:
            if high < _ARITH_HALF:
                pass
            elif low >= _ARITH_HALF:
                low -= _ARITH_HALF
                high -= _ARITH_HALF
                code -= _ARITH_HALF
            elif low >= _ARITH_QUARTER and high < _ARITH_THREE_QUARTERS:
                low -= _ARITH_QUARTER
                high -= _ARITH_QUARTER
                code -= _ARITH_QUARTER
            else:
                break
            low = low * 2
            high = high * 2 + 1
            code = code * 2 + reader.read_bit()
        return symbol

    result = bytearray()
    for _ in range(expected_length):
        symbol = next_symbol()
        if symbol == 256:
            raise ValidationError("unexpected end marker before declared length")
        result.append(symbol)
    if next_symbol() != 256:
        raise ValidationError("missing arithmetic end marker")
    return bytes(result)


def arith_stats(data: bytes) -> ArithmeticStats:
    raw = _arith_require_bytes(data, "data")
    encoded = arith_encode(raw)
    return ArithmeticStats(
        input_bytes=len(raw),
        encoded_bytes=len(encoded),
        distinct_bytes=len(set(raw)),
    )
