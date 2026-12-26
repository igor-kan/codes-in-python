"""Manacher's algorithm for longest palindromic substring in linear time.

Transforms the input with separator sentinels so odd- and even-length
palindromes are handled uniformly via mirror radius reuse.

Time complexity: O(n)
Space complexity: O(n)
"""

from __future__ import annotations


def longest_palindrome(s: str) -> str:
    """Return a longest contiguous palindromic substring of ``s``."""
    if len(s) <= 1:
        return s

    t = "^#" + "#".join(s) + "#$"
    n = len(t)
    p = [0] * n
    center = 0
    right = 0

    for i in range(1, n - 1):
        mirror = 2 * center - i
        if i < right:
            p[i] = min(right - i, p[mirror])
        while t[i + 1 + p[i]] == t[i - 1 - p[i]]:
            p[i] += 1
        if i + p[i] > right:
            center = i
            right = i + p[i]

    max_len = 0
    max_center = 0
    for i in range(1, n - 1):
        if p[i] > max_len:
            max_len = p[i]
            max_center = i

    start = (max_center - max_len) // 2
    return s[start : start + max_len]


if __name__ == "__main__":
    assert longest_palindrome("babad") in ("bab", "aba")
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("racecar") == "racecar"
    assert longest_palindrome("abacdfgdcaba") == "aba"
    assert longest_palindrome("") == ""
    assert longest_palindrome("x") == "x"
