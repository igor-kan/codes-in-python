"""Burrows-Wheeler Transform (BWT) and its exact linear-time inverse.

Rearranges a string into runs of similar characters (useful as a preprocessing
step for compression algorithms such as bzip2).
"""

from __future__ import annotations

from typing import Dict, List, Tuple


def bwt_encode(text: str) -> Tuple[str, int]:
    """Compute the Burrows-Wheeler Transform and primary index of ``text``."""
    if not text:
        return "", 0
    n = len(text)
    rotations = sorted(range(n), key=lambda i: text[i:] + text[:i])
    last_col = "".join(text[(i - 1) % n] for i in rotations)
    primary_index = rotations.index(0)
    return last_col, primary_index


def bwt_decode(transformed: str, primary_index: int) -> str:
    """Invert a Burrows-Wheeler Transform using the LF-mapping."""
    if not transformed:
        return ""
    n = len(transformed)
    # Rank each occurrence of every character in the last column
    counts: Dict[str, int] = {}
    ranks: List[int] = [0] * n
    for i, ch in enumerate(transformed):
        ranks[i] = counts.get(ch, 0)
        counts[ch] = ranks[i] + 1

    # Starting index of each character in the sorted first column
    first_pos: Dict[str, int] = {}
    total = 0
    for ch in sorted(counts):
        first_pos[ch] = total
        total += counts[ch]

    out: List[str] = [""] * n
    idx = primary_index
    for pos in range(n - 1, -1, -1):
        ch = transformed[idx]
        out[pos] = ch
        idx = first_pos[ch] + ranks[idx]
    return "".join(out)


if __name__ == "__main__":
    for sample in ("banana", "abracadabra", "mississippi", "a", ""):
        enc, idx = bwt_encode(sample)
        dec = bwt_decode(enc, idx)
        assert dec == sample
    assert bwt_encode("banana") == ("nnbaaa", 3)
