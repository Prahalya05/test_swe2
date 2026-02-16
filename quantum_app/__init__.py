"""
Quantum Computing Framework - A small quantum library similar to Qiskit
"""

__version__ = "1.0.0"

from .gates import (
    QuantumGate,
    XGate,
    YGate,
    ZGate,
    HadamardGate,
    SGate,
    TGate,
    CNOTGate,
    SwapGate,
)
from .circuit import QuantumCircuit
from .simulator import Simulator
from .utils import binary_to_decimal, decimal_to_binary

__all__ = [
    "QuantumGate",
    "XGate",
    "YGate",
    "ZGate",
    "HadamardGate",
    "SGate",
    "TGate",
    "CNOTGate",
    "SwapGate",
    "QuantumCircuit",
    "Simulator",
    "binary_to_decimal",
    "decimal_to_binary",
]
