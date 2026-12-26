"""Bloom filter probabilistic set membership structure.

Uses Kirsch-Mitzenmacher double hashing built on SHA-256 and BLAKE2b digests
to achieve zero false negatives and a tunable false-positive rate.
"""

from __future__ import annotations

import hashlib
import math
from typing import Iterator


class BloomFilter:
    """Space-efficient Bloom filter for string/bytes membership queries."""

    def __init__(self, expected_items: int, false_positive_rate: float = 0.01) -> None:
        if expected_items <= 0:
            raise ValueError("expected_items must be positive")
        if not (0.0 < false_positive_rate < 1.0):
            raise ValueError("false_positive_rate must be in (0, 1)")

        ln2 = math.log(2.0)
        self.num_bits = max(8, int(math.ceil(-expected_items * math.log(false_positive_rate) / (ln2 * ln2))))
        self.num_hashes = max(1, int(round((self.num_bits / expected_items) * ln2)))
        self._bits = bytearray((self.num_bits + 7) // 8)

    def _indices(self, item: str) -> Iterator[int]:
        raw = item.encode("utf-8")
        h1 = int.from_bytes(hashlib.sha256(raw).digest()[:8], "big")
        h2 = int.from_bytes(hashlib.blake2b(raw, digest_size=8).digest(), "big") | 1
        for i in range(self.num_hashes):
            yield (h1 + i * h2) % self.num_bits

    def add(self, item: str) -> None:
        """Insert ``item`` into the Bloom filter."""
        for idx in self._indices(item):
            self._bits[idx // 8] |= 1 << (idx % 8)

    def __contains__(self, item: str) -> bool:
        """Return ``False`` if definitely absent, ``True`` if possibly present."""
        return all((self._bits[idx // 8] >> (idx % 8)) & 1 for idx in self._indices(item))


if __name__ == "__main__":
    bf = BloomFilter(expected_items=500, false_positive_rate=0.01)
    present = [f"item-{i}" for i in range(500)]
    for x in present:
        bf.add(x)
    # Zero false negatives
    for x in present:
        assert x in bf
    # Low false-positive rate on unseen items
    false_positives = sum(1 for i in range(500, 1500) if f"item-{i}" in bf)
    assert false_positives < 40
