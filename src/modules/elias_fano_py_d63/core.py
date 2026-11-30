from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class EliasFano:
    def __init__(self, values) -> None:
        data = list(values)
        for idx, value in enumerate(data):
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise ValidationError("values must be nonnegative integers")
            if idx > 0 and value < data[idx - 1]:
                raise ValidationError("values must be nondecreasing")
        self._n = len(data)
        maximum = data[-1] if data else 0
        if self._n == 0:
            self._k = 1
        else:
            self._k = max(1, (maximum // max(1, self._n)).bit_length())
        self._mask = (1 << self._k) - 1
        self._lows = [value & self._mask for value in data]
        self._highs = [value >> self._k for value in data]
        self._ones = [high + idx for idx, high in enumerate(self._highs)]
        top = self._highs[-1] if self._highs else 0
        self._bits = self._n * self._k + self._n + (top + 1 if self._n else 0)

    def __len__(self) -> int:
        return self._n

    def __getitem__(self, index: int) -> int:
        if not isinstance(index, int) or index < 0 or index >= self._n:
            raise ValidationError("index out of range")
        return (self._highs[index] << self._k) | self._lows[index]

    def select(self, index: int) -> int:
        return self[index]

    def rank_le(self, probe: int) -> int:
        low = 0
        high = self._n
        while low < high:
            mid = (low + high) // 2
            if self[mid] <= probe:
                low = mid + 1
            else:
                high = mid
        return low

    def predecessor(self, probe: int) -> Optional[int]:
        count = self.rank_le(probe)
        if count == 0:
            return None
        return self[count - 1]

    def successor(self, probe: int) -> Optional[int]:
        low = 0
        high = self._n
        while low < high:
            mid = (low + high) // 2
            if self[mid] < probe:
                low = mid + 1
            else:
                high = mid
        if low >= self._n:
            return None
        return self[low]

    def __contains__(self, probe: object) -> bool:
        if not isinstance(probe, int) or isinstance(probe, bool):
            return False
        count = self.rank_le(probe)
        return count > 0 and self[count - 1] == probe

    def stats(self) -> EliasFanoStats:
        return EliasFanoStats(length=self._n, low_bits=self._k, bits=self._bits)
