from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class DoubleArrayTrieStats:
    words: int
    states: int
    slots: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "double_array_trie_py_d63"
    version: int = 1
