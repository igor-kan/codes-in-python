"""Knuth-Morris-Pratt (KMP) linear-time substring search algorithm.

Precomputes the longest proper prefix-suffix (LPS) failure table to avoid
backtracking over the text during mismatches.

Time complexity: O(n + m)
Space complexity: O(m)
"""

from __future__ import annotations

from typing import List


def build_lps(pattern: str) -> List[int]:
    """Build the longest proper prefix-which-is-also-suffix table."""
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps


def kmp_search(text: str, pattern: str) -> List[int]:
    """Return all starting indices where ``pattern`` occurs in ``text``."""
    if not pattern:
        return list(range(len(text) + 1))
    lps = build_lps(pattern)
    matches: List[int] = []
    i = 0
    j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                matches.append(i - j)
                j = lps[j - 1]
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1
    return matches


if __name__ == "__main__":
    assert kmp_search("abxabcabcaby", "abcaby") == [6]
    assert kmp_search("aaaaaa", "aa") == [0, 1, 2, 3, 4]
    assert kmp_search("hello world", "xyz") == []
    assert build_lps("ababaca") == [0, 0, 1, 2, 3, 0, 1]
