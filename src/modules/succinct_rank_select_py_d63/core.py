from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _bit_popcount(word: int) -> int:
    count = 0
    while word:
        word &= word - 1
        count += 1
    return count


class SuccinctBitVector:
    def __init__(self, bits) -> None:
        words: List[int] = []
        current = 0
        filled = 0
        self._n = 0
        self._ones = 0
        for bit in bits:
            if bit not in (0, 1):
                raise ValidationError("bitvector entries must be zero or one")
            if bit:
                current |= 1 << filled
                self._ones += 1
            filled += 1
            self._n += 1
            if filled == 64:
                words.append(current)
                current = 0
                filled = 0
        if filled:
            words.append(current)
        self._words = words
        self._cum = [0]
        for word in words:
            self._cum.append(self._cum[-1] + _bit_popcount(word))

    def __len__(self) -> int:
        return self._n

    def __getitem__(self, index: int) -> int:
        return self.access(index)

    def access(self, index: int) -> int:
        if not isinstance(index, int) or index < 0 or index >= self._n:
            raise ValidationError("bit index out of range")
        return (self._words[index // 64] >> (index % 64)) & 1

    def count(self) -> int:
        return self._ones

    def rank1(self, position: int) -> int:
        if not isinstance(position, int) or position < 0 or position > self._n:
            raise ValidationError("rank position out of range")
        word_index = position // 64
        remainder = position % 64
        total = self._cum[word_index]
        if remainder and word_index < len(self._words):
            total += _bit_popcount(self._words[word_index] & ((1 << remainder) - 1))
        return total

    def rank0(self, position: int) -> int:
        return position - self.rank1(position)

    def _word_for_count(self, counts: List[int], target: int) -> int:
        low = 0
        high = len(self._words)
        while low < high:
            mid = (low + high) // 2
            if counts[mid + 1] <= target:
                low = mid + 1
            else:
                high = mid
        return low

    def select1(self, k: int) -> int:
        if not isinstance(k, int) or k < 0 or k >= self._ones:
            raise ValidationError("select index out of range")
        word_index = self._word_for_count(self._cum, k)
        need = k - self._cum[word_index]
        word = self._words[word_index]
        for offset in range(64):
            if (word >> offset) & 1:
                if need == 0:
                    return word_index * 64 + offset
                need -= 1
        raise ValidationError("select failed")

    def select0(self, k: int) -> int:
        zeros = self._n - self._ones
        if not isinstance(k, int) or k < 0 or k >= zeros:
            raise ValidationError("select index out of range")
        counts = [idx * 64 - self._cum[idx] for idx in range(len(self._words) + 1)]
        word_index = self._word_for_count(counts, k)
        need = k - counts[word_index]
        word = self._words[word_index]
        for offset in range(64):
            if ((word >> offset) & 1) == 0:
                if need == 0:
                    return word_index * 64 + offset
                need -= 1
        raise ValidationError("select failed")

    def stats(self) -> BitVectorStats:
        return BitVectorStats(length=self._n, ones=self._ones, words=len(self._words))
