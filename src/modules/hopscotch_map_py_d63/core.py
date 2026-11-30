from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

_MASK64 = (1 << 64) - 1
_HOP_WINDOW = 8


def _hop_mix(key: int) -> int:
    x = key & _MASK64
    x ^= x >> 33
    x = (x * 0xFF51AFD7ED558CCD) & _MASK64
    x ^= x >> 33
    x = (x * 0xC4CEB9FE1A85EC53) & _MASK64
    x ^= x >> 33
    return x


class HopscotchMap:
    def __init__(self, capacity: int = 16) -> None:
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity < 1:
            raise ValidationError("capacity must be a positive integer")
        cap = 8
        while cap < capacity:
            cap <<= 1
        self._cap = cap
        self._mask = cap - 1
        self._keys: List[Optional[int]] = [None] * cap
        self._values: List[int] = [0] * cap
        self._hops: List[int] = [0] * cap
        self._used = 0

    def __len__(self) -> int:
        return self._used

    def __contains__(self, key: object) -> bool:
        return isinstance(key, int) and self._find(key) >= 0

    def _check_key(self, key: object) -> int:
        if not isinstance(key, int) or isinstance(key, bool) or key < 0:
            raise ValidationError("keys must be nonnegative integers")
        return key

    def _find(self, key: int) -> int:
        home = _hop_mix(key) & self._mask
        bits = self._hops[home]
        while bits:
            low = bits & -bits
            offset = low.bit_length() - 1
            idx = (home + offset) & self._mask
            if self._keys[idx] == key:
                return idx
            bits ^= low
        return -1

    def _grow(self) -> None:
        items = list(self.items())
        cap = self._cap << 1
        self._cap = cap
        self._mask = cap - 1
        self._keys = [None] * cap
        self._values = [0] * cap
        self._hops = [0] * cap
        self._used = 0
        for key, value in items:
            self._insert(key, value)

    def _insert(self, key: int, value: int) -> None:
        home = _hop_mix(key) & self._mask
        for offset in range(_HOP_WINDOW):
            idx = (home + offset) & self._mask
            if self._keys[idx] is None:
                self._keys[idx] = key
                self._values[idx] = value
                self._hops[home] |= 1 << offset
                self._used += 1
                return
        empty = (home + _HOP_WINDOW) & self._mask
        while self._keys[empty] is not None:
            empty = (empty + 1) & self._mask
        while ((empty - home) & self._mask) >= _HOP_WINDOW:
            moved = False
            for step in range(1, _HOP_WINDOW):
                cand = (empty - step) & self._mask
                other = self._keys[cand]
                if other is None:
                    continue
                other_home = _hop_mix(other) & self._mask
                if ((empty - other_home) & self._mask) < _HOP_WINDOW:
                    self._keys[empty] = other
                    self._values[empty] = self._values[cand]
                    self._keys[cand] = None
                    self._hops[other_home] &= ~(1 << ((cand - other_home) & self._mask))
                    self._hops[other_home] |= 1 << ((empty - other_home) & self._mask)
                    empty = cand
                    moved = True
                    break
            if not moved:
                self._grow()
                self._insert(key, value)
                return
        self._keys[empty] = key
        self._values[empty] = value
        self._hops[home] |= 1 << ((empty - home) & self._mask)
        self._used += 1

    def put(self, key: int, value: int) -> bool:
        key = self._check_key(key)
        if not isinstance(value, int):
            raise ValidationError("values must be integers")
        idx = self._find(key)
        if idx >= 0:
            self._values[idx] = value
            return True
        if (self._used + 1) * 4 >= self._cap * 3:
            self._grow()
        self._insert(key, value)
        return True

    def get(self, key: int, default: Optional[int] = None) -> Optional[int]:
        key = self._check_key(key)
        idx = self._find(key)
        if idx < 0:
            return default
        return self._values[idx]

    def remove(self, key: int) -> bool:
        key = self._check_key(key)
        idx = self._find(key)
        if idx < 0:
            return False
        home = _hop_mix(key) & self._mask
        self._hops[home] &= ~(1 << ((idx - home) & self._mask))
        self._keys[idx] = None
        self._values[idx] = 0
        self._used -= 1
        return True

    def items(self) -> List[Tuple[int, int]]:
        out: List[Tuple[int, int]] = []
        for idx in range(self._cap):
            key = self._keys[idx]
            if key is not None:
                out.append((key, self._values[idx]))
        return out

    def keys(self) -> List[int]:
        return [key for key, _ in self.items()]

    def stats(self) -> HopscotchStats:
        return HopscotchStats(capacity=self._cap, size=self._used, load=self._used / self._cap)
