"""
Example 1: Basic Quantum Operations
Demonstrates basic quantum gates and measurements
"""
from quantum_app import QuantumCircuit, Simulator
from quantum_app.utils import print_results


def example_1_single_qubit():
    """Apply single-qubit gates"""
    print("\n" + "="*60)
    print("Example 1.1: Hadamard Gate (Create Superposition)")
    print("="*60)

    circuit = QuantumCircuit(1, name="Single Hadamard")
    circuit.h(0)  # Create superposition

    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)
    result.print_state()

    # Measure multiple times
    counts = simulator.measure(circuit, shots=1000)
    print_results(counts, "Measurement Results (1000 shots)")


def example_2_pauli_gates():
    """Demonstrate Pauli gates"""
    print("\n" + "="*60)
    print("Example 1.2: Pauli Gates (X, Y, Z)")
    print("="*60)

    # Pauli-X: Flips |0> to |1>
    circuit_x = QuantumCircuit(1, name="Pauli-X")
    circuit_x.x(0)

    print("\nPauli-X Gate:")
    print(circuit_x)

    simulator = Simulator()
    counts = simulator.measure(circuit_x, shots=100)
    print_results(counts)

    # Pauli-Z: Phase flip
    circuit_z = QuantumCircuit(1, name="Pauli-Z")
    circuit_z.h(0).z(0).h(0)  # Should return to |0>

    print("\nPauli-Z with Hadamard:")
    print(circuit_z)

    result = simulator.execute(circuit_z)
    result.print_state()


def example_3_phase_gates():
    """Demonstrate phase gates (S and T)"""
    print("\n" + "="*60)
    print("Example 1.3: Phase Gates (S and T)")
    print("="*60)

    circuit = QuantumCircuit(2, name="Phase Gates")
    circuit.h(0).s(0)  # S gate adds phase
    circuit.h(1).t(1)  # T gate adds pi/4 phase

    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)
    result.print_state()


def example_4_h_h():
    """Hadamard twice should return to original state"""
    print("\n" + "="*60)
    print("Example 1.4: Double Hadamard")
    print("="*60)

    circuit = QuantumCircuit(1, name="H-H")
    circuit.h(0).h(0)  # Two Hadamards

    print(circuit)

    simulator = Simulator()
    counts = simulator.measure(circuit, shots=1000)
    print_results(counts, "Should be all |0>")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("QUANTUM APP - Basic Examples")
    print("="*60)

    example_1_single_qubit()
    example_2_pauli_gates()
    example_3_phase_gates()
    example_4_h_h()

    print("\n" + "="*60)
    print("Examples completed!")
    print("="*60)
