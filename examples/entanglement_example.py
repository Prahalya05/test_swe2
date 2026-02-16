"""
Example 2: Entanglement and Multi-qubit Operations
Demonstrates Bell pairs, GHZ states, and CNOT/SWAP gates
"""
from quantum_app import QuantumCircuit, Simulator
from quantum_app.utils import print_results, create_bell_pair, create_ghz_state


def example_1_bell_pair():
    """Create and measure Bell pairs (entangled states)"""
    print("\n" + "="*60)
    print("Example 2.1: Bell Pair (Entanglement)")
    print("="*60)

    # Bell pair: |Φ+> = (|00> + |11>)/√2
    circuit = create_bell_pair()

    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)
    print("\nQuantum State (entangled):")
    result.print_state()

    counts = simulator.measure(circuit, shots=1000)
    print_results(counts, "Measurement Results (1000 shots)")
    print("\nNotice: Only |00> and |11> appear (qubits are correlated)")


def example_2_bell_pairs_all():
    """Create all four Bell states"""
    print("\n" + "="*60)
    print("Example 2.2: All Four Bell States")
    print("="*60)

    bell_states = [
        ("Φ+", lambda: QuantumCircuit(2).h(0).cnot(0, 1)),
        ("Φ-", lambda: QuantumCircuit(2).h(0).cnot(0, 1).z(0)),
        ("Ψ+", lambda: QuantumCircuit(2).x(0).h(0).cnot(0, 1)),
        ("Ψ-", lambda: QuantumCircuit(2).x(0).h(0).cnot(0, 1).z(0)),
    ]

    simulator = Simulator()

    for name, circuit_builder in bell_states:
        circuit = circuit_builder()
        circuit.name = f"Bell {name}"

        print(f"\nBell {name}:")
        result = simulator.execute(circuit)
        probs = result.get_probabilities()
        for state, prob in sorted(probs.items()):
            print(f"  |{state}>: {prob:.4f}")


def example_3_ghz_state():
    """Create GHZ state (3-qubit entanglement)"""
    print("\n" + "="*60)
    print("Example 2.3: GHZ State (3-qubit Entanglement)")
    print("="*60)

    circuit = create_ghz_state(3)

    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)
    print("\nQuantum State (3-qubit entanglement):")
    result.print_state()

    counts = simulator.measure(circuit, shots=1000)
    print_results(counts, "Measurement Results (1000 shots)")
    print("\nNotice: Only |000> and |111> appear (all qubits correlated)")


def example_4_cnot_chain():
    """CNOT chain creates entanglement"""
    print("\n" + "="*60)
    print("Example 2.4: CNOT Chain")
    print("="*60)

    circuit = QuantumCircuit(3, name="CNOT Chain")
    circuit.h(0)  # Hadamard on first qubit
    circuit.cnot(0, 1)  # CNOT: 0 -> 1
    circuit.cnot(1, 2)  # CNOT: 1 -> 2

    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)
    print("\nQuantum State:")
    result.print_state()


def example_5_swap_gate():
    """Demonstrate SWAP gate"""
    print("\n" + "="*60)
    print("Example 2.5: SWAP Gate")
    print("="*60)

    circuit = QuantumCircuit(2, name="SWAP Demo")
    circuit.x(0)  # |1> on first qubit
    circuit.swap(0, 1)  # Swap qubits

    print("\nBefore SWAP: |1>|0> = |10>")
    print(circuit)

    simulator = Simulator()
    counts = simulator.measure(circuit, shots=100)
    print_results(counts, "After SWAP: should be |01>")


def example_6_superposition():
    """Create superposition of all states"""
    print("\n" + "="*60)
    print("Example 2.6: Superposition of All States")
    print("="*60)

    circuit = QuantumCircuit(2, name="Superposition")
    circuit.h(0).h(1)  # Hadamard on both qubits

    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)
    print("\nQuantum State (equal superposition):")
    probs = result.get_probabilities()
    for state in sorted(probs.keys()):
        print(f"  |{state}>: {probs[state]:.4f} (25%)")

    counts = simulator.measure(circuit, shots=400)
    print_results(counts, "Measurement Results (400 shots)")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("QUANTUM APP - Entanglement Examples")
    print("="*60)

    example_1_bell_pair()
    example_2_bell_pairs_all()
    example_3_ghz_state()
    example_4_cnot_chain()
    example_5_swap_gate()
    example_6_superposition()

    print("\n" + "="*60)
    print("Examples completed!")
    print("="*60)
