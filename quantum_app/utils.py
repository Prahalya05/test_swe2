"""
Utility functions for quantum computing
"""
import numpy as np


def binary_to_decimal(binary_string):
    """Convert binary string to decimal"""
    return int(binary_string, 2)


def decimal_to_binary(decimal, num_bits):
    """Convert decimal to binary string with specified number of bits"""
    return format(decimal, f"0{num_bits}b")


def create_bell_pair():
    """Create a Bell pair (entangled qubits) circuit"""
    from .circuit import QuantumCircuit

    circuit = QuantumCircuit(2, name="Bell Pair")
    circuit.h(0).cnot(0, 1)
    return circuit


def create_ghz_state(num_qubits):
    """Create a GHZ state (multi-qubit entanglement)"""
    from .circuit import QuantumCircuit

    circuit = QuantumCircuit(num_qubits, name="GHZ State")
    circuit.h(0)
    for i in range(1, num_qubits):
        circuit.cnot(0, i)
    return circuit


def create_superposition(num_qubits):
    """Create equal superposition of all states"""
    from .circuit import QuantumCircuit

    circuit = QuantumCircuit(num_qubits, name="Superposition")
    for i in range(num_qubits):
        circuit.h(i)
    return circuit


def create_w_state(num_qubits):
    """Create a W state"""
    from .circuit import QuantumCircuit

    circuit = QuantumCircuit(num_qubits, name="W State")

    if num_qubits == 2:
        circuit.x(0).h(0).cnot(0, 1).h(0).x(0)
    else:
        # Simplified W state construction
        circuit.x(0)
        for i in range(1, num_qubits):
            circuit.h(i)

    return circuit


def analyze_measurement_results(counts, num_qubits):
    """Analyze measurement results"""
    from .circuit import QuantumCircuit

    total_shots = sum(counts.values())
    analysis = {
        "total_shots": total_shots,
        "num_qubits": num_qubits,
        "results": {},
        "most_likely": None,
        "most_likely_count": 0,
    }

    for binary_state, count in counts.items():
        probability = count / total_shots
        analysis["results"][binary_state] = {
            "count": count,
            "probability": probability,
            "decimal": binary_to_decimal(binary_state),
        }

        if count > analysis["most_likely_count"]:
            analysis["most_likely"] = binary_state
            analysis["most_likely_count"] = count

    return analysis


def print_results(counts, title="Measurement Results"):
    """Print measurement results in a nice format"""
    print(f"\n{title}")
    print("=" * 50)

    total_shots = sum(counts.values())

    for state, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        probability = count / total_shots
        bar_length = int(probability * 30)
        bar = "█" * bar_length
        print(f"|{state}> : {count:4d} ({probability:6.2%}) {bar}")

    print("=" * 50)
