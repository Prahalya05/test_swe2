"""
Quantum Circuit implementation
"""
import numpy as np
from .gates import (
    PauliXGate,
    PauliYGate,
    PauliZGate,
    HadamardGate,
    SGate,
    TGate,
    CNOTGate,
    SwapGate,
)


class QuantumCircuit:
    """A quantum circuit that can apply gates to qubits"""

    def __init__(self, num_qubits, name="quantum_circuit"):
        """
        Initialize a quantum circuit with n qubits
        
        Args:
            num_qubits: Number of qubits in the circuit
            name: Name of the circuit
        """
        self.num_qubits = num_qubits
        self.name = name
        self.gates = []  # Store gates applied to the circuit
        self.measurements = {}  # Store measurement results

    def x(self, qubit):
        """Apply Pauli-X (NOT) gate"""
        if qubit >= self.num_qubits:
            raise ValueError(f"Qubit {qubit} out of range")
        self.gates.append(PauliXGate(qubit))
        return self

    def y(self, qubit):
        """Apply Pauli-Y gate"""
        if qubit >= self.num_qubits:
            raise ValueError(f"Qubit {qubit} out of range")
        self.gates.append(PauliYGate(qubit))
        return self

    def z(self, qubit):
        """Apply Pauli-Z gate"""
        if qubit >= self.num_qubits:
            raise ValueError(f"Qubit {qubit} out of range")
        self.gates.append(PauliZGate(qubit))
        return self

    def h(self, qubit):
        """Apply Hadamard gate"""
        if qubit >= self.num_qubits:
            raise ValueError(f"Qubit {qubit} out of range")
        self.gates.append(HadamardGate(qubit))
        return self

    def s(self, qubit):
        """Apply S (phase) gate"""
        if qubit >= self.num_qubits:
            raise ValueError(f"Qubit {qubit} out of range")
        self.gates.append(SGate(qubit))
        return self

    def t(self, qubit):
        """Apply T gate"""
        if qubit >= self.num_qubits:
            raise ValueError(f"Qubit {qubit} out of range")
        self.gates.append(TGate(qubit))
        return self

    def cx(self, control, target):
        """Apply CNOT (Controlled-X) gate"""
        if control >= self.num_qubits or target >= self.num_qubits:
            raise ValueError(f"Qubit out of range")
        if control == target:
            raise ValueError("Control and target qubits must be different")
        self.gates.append(CNOTGate(control, target))
        return self

    def cnot(self, control, target):
        """Alias for cx"""
        return self.cx(control, target)

    def swap(self, qubit1, qubit2):
        """Apply SWAP gate"""
        if qubit1 >= self.num_qubits or qubit2 >= self.num_qubits:
            raise ValueError(f"Qubit out of range")
        if qubit1 == qubit2:
            raise ValueError("Qubits must be different")
        self.gates.append(SwapGate(qubit1, qubit2))
        return self

    def measure(self, qubit, classical_bit=None):
        """Mark a qubit for measurement"""
        if qubit >= self.num_qubits:
            raise ValueError(f"Qubit {qubit} out of range")
        self.measurements[qubit] = classical_bit
        return self

    def get_gates(self):
        """Get list of gates in the circuit"""
        return self.gates

    def get_circuit_diagram(self):
        """Return a simple string representation of the circuit"""
        lines = [f"Circuit: {self.name} ({self.num_qubits} qubits)"]
        lines.append("-" * 50)
        for i, gate in enumerate(self.gates):
            lines.append(f"{i}: {gate}")
        if self.measurements:
            lines.append("Measurements:")
            for qubit, cbit in self.measurements.items():
                lines.append(f"  q[{qubit}] -> c[{cbit}]")
        return "\n".join(lines)

    def __str__(self):
        return self.get_circuit_diagram()

    def __repr__(self):
        return f"QuantumCircuit({self.num_qubits}, name='{self.name}')"
