"""Rabin-Karp substring search using polynomial rolling hashing.

Compares rolling hash values modulo a large prime and verifies candidate
positions directly to eliminate hash-collision false positives.

Average time complexity: O(n + m)
Worst-case time complexity: O(n * m)
"""

from __future__ import annotations

from typing import List


def rabin_karp_search(
    text: str,
    pattern: str,
    base: int = 256,
    mod: int = 1_000_000_007,
) -> List[int]:
    """Return all starting indices of ``pattern`` inside ``text``."""
    n, m = len(text), len(pattern)
    if m == 0:
        return list(range(n + 1))
    if m > n:
        return []

    high_pow = pow(base, m - 1, mod)
    pat_hash = 0
    win_hash = 0
    for i in range(m):
        pat_hash = (pat_hash * base + ord(pattern[i])) % mod
        win_hash = (win_hash * base + ord(text[i])) % mod

    matches: List[int] = []
    for i in range(n - m + 1):
        if pat_hash == win_hash and text[i : i + m] == pattern:
            matches.append(i)
        if i < n - m:
            win_hash = (win_hash - ord(text[i]) * high_pow) % mod
            win_hash = (win_hash * base + ord(text[i + m])) % mod
    return matches


if __name__ == "__main__":
    assert rabin_karp_search("GEEKS FOR GEEKS", "GEEK") == [0, 10]
    assert rabin_karp_search("abababa", "aba") == [0, 2, 4]
    assert rabin_karp_search("short", "longer") == []
    assert rabin_karp_search("abc", "def") == []
