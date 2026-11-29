from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

from collections import deque

MASK64 = (1 << 64) - 1
_GOLDEN = 0x9E3779B97F4A7C15
_SALT0 = 0xD6E8FEB86659FD93


def _mix64(value: int) -> int:
    value &= MASK64
    value = ((value ^ (value >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    value = ((value ^ (value >> 27)) * 0x94D049BB133111EB) & MASK64
    return (value ^ (value >> 31)) & MASK64


def _hash64(data: bytes, salt: int) -> int:
    acc = (1469598103934665603 ^ (salt & MASK64)) & MASK64
    for byte in data:
        acc = ((acc ^ byte) * 1099511628211) & MASK64
    return _mix64(acc)


class XorFilter:
    def __init__(self, keys, seed: int = _GOLDEN, fingerprint_bits: int = 8) -> None:
        if fingerprint_bits not in (8, 16):
            raise ValidationError("fingerprint_bits must be 8 or 16")
        unique: List[bytes] = []
        seen = set()
        for key in keys:
            if not isinstance(key, (bytes, bytearray)):
                raise ValidationError("xor filter keys must be bytes")
            material = bytes(key)
            if material not in seen:
                seen.add(material)
                unique.append(material)
        if not unique:
            raise ValidationError("xor filter requires at least one key")
        self.keys = unique
        self.fingerprint_bits = fingerprint_bits
        self.slots = 0
        self.seed = 0
        self.attempts = 0
        self._blocks = 1
        self._table: List[int] = []
        self._build(seed & MASK64)

    def __len__(self) -> int:
        return len(self.keys)

    def _positions(self, key: bytes, seed: int, blocks: int) -> Tuple[int, int, int]:
        first = 3 * (_hash64(key, seed ^ _GOLDEN) % blocks)
        second = 3 * (_hash64(key, seed ^ (2 * _GOLDEN)) % blocks) + 1
        third = 3 * (_hash64(key, seed ^ (3 * _GOLDEN)) % blocks) + 2
        return first, second, third

    def _fingerprint(self, key: bytes, seed: int) -> int:
        return _hash64(key, seed ^ _SALT0) >> (64 - self.fingerprint_bits)

    def _build(self, seed: int) -> None:
        attempt_seed = seed
        count = len(self.keys)
        for attempt in range(1, 33):
            blocks = max(1, int(math.ceil(count * 1.23 / 3.0)))
            slots = blocks * 3
            counts = [0] * slots
            cell_keys: Dict[int, List[int]] = {}
            positions: List[Tuple[int, int, int]] = []
            prints: List[int] = []
            for idx, key in enumerate(self.keys):
                pos = self._positions(key, attempt_seed, blocks)
                positions.append(pos)
                prints.append(self._fingerprint(key, attempt_seed))
                for cell in pos:
                    counts[cell] += 1
                    cell_keys.setdefault(cell, []).append(idx)
            queue = deque(cell for cell, degree in enumerate(counts) if degree == 1)
            peeled = [False] * count
            order: List[Tuple[int, int]] = []
            while queue:
                cell = queue.popleft()
                if counts[cell] != 1:
                    continue
                chosen = -1
                for candidate in cell_keys.get(cell, ()):
                    if not peeled[candidate]:
                        chosen = candidate
                        break
                if chosen < 0:
                    continue
                peeled[chosen] = True
                order.append((chosen, cell))
                for other in positions[chosen]:
                    counts[other] -= 1
                    if counts[other] == 1:
                        queue.append(other)
            if len(order) == count:
                table = [0] * slots
                for idx, cell in reversed(order):
                    pos = positions[idx]
                    others = [p for p in pos if p != cell]
                    table[cell] = prints[idx] ^ table[others[0]] ^ table[others[1]]
                self._blocks = blocks
                self._table = table
                self.slots = slots
                self.seed = attempt_seed
                self.attempts = attempt
                return
            attempt_seed = (attempt_seed + _GOLDEN) & MASK64
        raise ValidationError("xor filter construction failed after 32 seeds")

    def contains(self, key) -> bool:
        if not isinstance(key, (bytes, bytearray)):
            raise ValidationError("xor filter keys must be bytes")
        material = bytes(key)
        first, second, third = self._positions(material, self.seed, self._blocks)
        value = self._table[first] ^ self._table[second] ^ self._table[third]
        return value == self._fingerprint(material, self.seed)

    def stats(self) -> XorFilterStats:
        return XorFilterStats(keys=len(self.keys), slots=self.slots, seed=self.seed, attempts=self.attempts)
