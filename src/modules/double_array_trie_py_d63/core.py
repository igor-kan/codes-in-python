from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class _DaNode:
    __slots__ = ("children", "terminal")

    def __init__(self) -> None:
        self.children: Dict[int, "_DaNode"] = {}
        self.terminal = False


class DoubleArrayTrie:
    def __init__(self) -> None:
        self._base: List[int] = [0]
        self._check: List[int] = [-1]
        self._terminal: List[bool] = [False]
        self._wordset: set = set()

    def _ensure(self, idx: int) -> None:
        while len(self._check) <= idx:
            self._base.append(0)
            self._check.append(-1)
            self._terminal.append(False)

    def _transition(self, state: int, code: int) -> int:
        idx = self._base[state] + code
        if idx < len(self._check) and self._check[idx] == state:
            return idx
        return -1

    def _rebuild(self) -> None:
        root = _DaNode()
        for word in self._wordset:
            node = root
            for ch in word:
                code = ord(ch)
                child = node.children.get(code)
                if child is None:
                    child = _DaNode()
                    node.children[code] = child
                node = child
            node.terminal = True
        self._base = [0]
        self._check = [-1]
        self._terminal = [False]
        stack = [(root, 0)]
        while stack:
            node, state = stack.pop()
            codes = sorted(node.children)
            if not codes:
                self._base[state] = 0
                continue
            base = 1
            while True:
                ok = True
                for code in codes:
                    idx = base + code
                    self._ensure(idx)
                    if self._check[idx] != -1:
                        ok = False
                        break
                if ok:
                    break
                base += 1
            self._base[state] = base
            for code in codes:
                child = node.children[code]
                idx = base + code
                self._check[idx] = state
                self._terminal[idx] = child.terminal
                stack.append((child, idx))
        if root.terminal:
            self._terminal[0] = True

    def insert(self, word: str) -> bool:
        if not isinstance(word, str):
            raise ValidationError("trie keys must be strings")
        for ch in word:
            code = ord(ch)
            if code == 0 or code > 0xFFFF:
                raise ValidationError("characters must be nonzero and at most U+FFFF")
        if word in self._wordset:
            return False
        self._wordset.add(word)
        self._rebuild()
        return True

    def _walk(self, text: str) -> int:
        if not isinstance(text, str):
            return -1
        state = 0
        for ch in text:
            state = self._transition(state, ord(ch))
            if state < 0:
                return -1
        return state

    def contains(self, word: str) -> bool:
        state = self._walk(word)
        return state >= 0 and self._terminal[state]

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) >= 0

    def longest_prefix(self, text: str) -> int:
        if not isinstance(text, str):
            raise ValidationError("text must be a string")
        state = 0
        best = 0
        if self._terminal[0]:
            best = 0
        for pos, ch in enumerate(text):
            state = self._transition(state, ord(ch))
            if state < 0:
                break
            if self._terminal[state]:
                best = pos + 1
        return best

    def __len__(self) -> int:
        return len(self._wordset)

    def stats(self) -> DoubleArrayTrieStats:
        return DoubleArrayTrieStats(words=len(self._wordset), states=len(self._check), slots=len(self._check))
