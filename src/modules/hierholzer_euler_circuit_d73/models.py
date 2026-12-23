from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class EulerCircuitResult:
    circuit: Tuple[int, ...]
    edge_count: int
    exists: bool

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "hierholzer_euler_circuit_d73"
    version: int = 1
