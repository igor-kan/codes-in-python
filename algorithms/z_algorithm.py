"""Z-algorithm for linear-time string Z-array computation and pattern matching.

For a string ``S``, ``Z[i]`` is the length of the longest substring starting
at ``i`` that is also a prefix of ``S``.

Time complexity: O(n)
Space complexity: O(n)
"""

from __future__ import annotations

from typing import List


def z_function(s: str) -> List[int]:
    """Compute the Z-array for string ``s``."""
    n = len(s)
    z = [0] * n
    left = 0
    right = 0
    for i in range(1, n):
        if i <= right:
            z[i] = min(right - i + 1, z[i - left])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > right:
            left = i
            right = i + z[i] - 1
    return z


def z_search(text: str, pattern: str) -> List[int]:
    """Find all occurrences of ``pattern`` in ``text`` using the Z-algorithm."""
    if not pattern:
        return list(range(len(text) + 1))
    sentinel = "\x00"
    combined = pattern + sentinel + text
    z = z_function(combined)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(combined)) if z[i] == m]


if __name__ == "__main__":
    assert z_function("aabxaabxcaabxaabxay") == [
        0, 1, 0, 0, 4, 1, 0, 0, 0, 8, 1, 0, 0, 5, 1, 0, 0, 1, 0
    ]
    assert z_search("abracadabra", "abra") == [0, 7]
    assert z_search("mississippi", "iss") == [1, 4]
    assert z_search("abcdef", "gh") == []
