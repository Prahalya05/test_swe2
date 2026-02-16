"""
Quantum Gates implementation
"""
import numpy as np
from abc import ABC, abstractmethod


class QuantumGate(ABC):
    """Base class for all quantum gates"""

    def __init__(self, name, qubits):
        self.name = name
        self.qubits = qubits  # List of qubit indices this gate acts on

    @abstractmethod
    def get_matrix(self):
        """Return the matrix representation of the gate"""
        pass

    def __repr__(self):
        return f"{self.name} gate on qubits {self.qubits}"


class PauliXGate(QuantumGate):
    """Pauli-X gate (NOT gate)"""

    def __init__(self, qubit):
        super().__init__("X", [qubit])

    def get_matrix(self):
        return np.array([[0, 1], [1, 0]], dtype=complex)


class PauliYGate(QuantumGate):
    """Pauli-Y gate"""

    def __init__(self, qubit):
        super().__init__("Y", [qubit])

    def get_matrix(self):
        return np.array([[0, -1j], [1j, 0]], dtype=complex)


class PauliZGate(QuantumGate):
    """Pauli-Z gate"""

    def __init__(self, qubit):
        super().__init__("Z", [qubit])

    def get_matrix(self):
        return np.array([[1, 0], [0, -1]], dtype=complex)


class HadamardGate(QuantumGate):
    """Hadamard gate - creates superposition"""

    def __init__(self, qubit):
        super().__init__("H", [qubit])

    def get_matrix(self):
        return np.sqrt(2) / 2 * np.array([[1, 1], [1, -1]], dtype=complex)


class SGate(QuantumGate):
    """S gate (phase gate)"""

    def __init__(self, qubit):
        super().__init__("S", [qubit])

    def get_matrix(self):
        return np.array([[1, 0], [0, 1j]], dtype=complex)


class TGate(QuantumGate):
    """T gate"""

    def __init__(self, qubit):
        super().__init__("T", [qubit])

    def get_matrix(self):
        return np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype=complex)


class CNOTGate(QuantumGate):
    """CNOT gate (Controlled-NOT)"""

    def __init__(self, control, target):
        super().__init__("CNOT", [control, target])
        self.control = control
        self.target = target

    def get_matrix(self):
        # For 2-qubit system
        matrix = np.array(
            [
                [1, 0, 0, 0],
                [0, 1, 0, 0],
                [0, 0, 0, 1],
                [0, 0, 1, 0],
            ],
            dtype=complex,
        )
        return matrix


class SwapGate(QuantumGate):
    """SWAP gate - swaps two qubits"""

    def __init__(self, qubit1, qubit2):
        super().__init__("SWAP", [qubit1, qubit2])
        self.qubit1 = qubit1
        self.qubit2 = qubit2

    def get_matrix(self):
        # For 2-qubit system
        matrix = np.array(
            [
                [1, 0, 0, 0],
                [0, 0, 1, 0],
                [0, 1, 0, 0],
                [0, 0, 0, 1],
            ],
            dtype=complex,
        )
        return matrix


# Convenient gate functions
def XGate(qubit):
    return PauliXGate(qubit)


def YGate(qubit):
    return PauliYGate(qubit)


def ZGate(qubit):
    return PauliZGate(qubit)


def HGate(qubit):
    return HadamardGate(qubit)


def SqrtXGate(qubit):
    """Square root of X gate"""
    gate = QuantumGate.__subclasses__()[0].__new__(QuantumGate)
    gate.name = "SqrtX"
    gate.qubits = [qubit]
    for cls in [PauliXGate, PauliYGate]:
        pass

    class SqrtX(QuantumGate):
        def __init__(self, q):
            super().__init__("SqrtX", [q])

        def get_matrix(self):
            return np.array([[1 + 1j, 1 - 1j], [1 - 1j, 1 + 1j]], dtype=complex) / 2

    return SqrtX(qubit)
