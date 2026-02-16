"""
Example 3: Quantum Algorithms
Demonstrates simple quantum algorithms
"""
from quantum_app import QuantumCircuit, Simulator
from quantum_app.utils import print_results, binary_to_decimal


def example_1_deutsch_algorithm():
    """
    Deutsch Algorithm - determines if a function is balanced or constant
    """
    print("\n" + "="*60)
    print("Example 3.1: Deutsch Algorithm")
    print("="*60)

    def oracle_constant_0(qc):
        """Constant function f(x) = 0 (identity)"""
        return qc

    def oracle_constant_1(qc):
        """Constant function f(x) = 1"""
        qc.z(0)
        return qc

    def oracle_balanced(qc):
        """Balanced function f(x) = x"""
        qc.cnot(0, 1)
        return qc

    def deutsch_algorithm(oracle_func, oracle_name):
        circuit = QuantumCircuit(2, name=f"Deutsch - {oracle_name}")

        # Prepare state
        circuit.x(1)  # |1>
        circuit.h(0).h(1)  # Superposition

        # Apply oracle
        oracle_func(circuit)

        # Final Hadamard
        circuit.h(0)

        simulator = Simulator()
        counts = simulator.measure(circuit, shots=100)

        result = "Constant" if "0" in max(counts, key=counts.get) else "Balanced"
        print(f"\nOracle: {oracle_name}")
        print(f"Result: {result}")
        print_results(counts)

        return result

    deutsch_algorithm(oracle_constant_0, "Constant f(x)=0")
    deutsch_algorithm(oracle_constant_1, "Constant f(x)=1")
    deutsch_algorithm(oracle_balanced, "Balanced f(x)=x")


def example_2_hidden_shift():
    """
    Simon's Algorithm - finds a hidden shift in a function
    """
    print("\n" + "="*60)
    print("Example 3.2: Simon's Algorithm Simplified")
    print("="*60)

    # Simple 2-qubit example
    circuit = QuantumCircuit(4, name="Simon's Algorithm")

    # Query qubits
    circuit.h(0).h(1)  # Superposition

    # Oracle: marks a pattern
    circuit.cnot(0, 2)
    circuit.cnot(1, 3)

    # Final Hadamard
    circuit.h(0).h(1)

    simulator = Simulator()
    counts = simulator.measure(circuit, shots=100)

    print("\nSearching for hidden pattern...")
    print_results(counts)


def example_3_quantum_coin_flip():
    """
    Fair coin flip using quantum mechanics
    """
    print("\n" + "="*60)
    print("Example 3.3: Quantum Coin Flip")
    print("="*60)

    circuit = QuantumCircuit(1, name="Quantum Coin Flip")
    circuit.h(0)  # 50% |0>, 50% |1>

    simulator = Simulator()
    counts = simulator.measure(circuit, shots=1000)

    print("Flipping a quantum coin 1000 times:")
    print_results(counts)
    print("\nNotice: Nearly 50% Heads (|0>) and 50% Tails (|1>)")


def example_4_search_algorithm():
    """
    Grover-inspired search algorithm - searches for a target state
    """
    print("\n" + "="*60)
    print("Example 3.4: Quantum Search (Grover-like)")
    print("="*60)

    target_state = "11"  # Target: both qubits in |1>

    circuit = QuantumCircuit(2, name="Quantum Search")

    # Step 1: Create superposition
    circuit.h(0).h(1)

    # Step 2: Oracle - mark the target state
    # For |11>, apply Z on both qubits
    circuit.z(0).z(1)

    # Step 3: Diffusion operator (simplified)
    circuit.h(0).h(1)
    circuit.x(0).x(1)
    circuit.cnot(0, 1)
    circuit.x(0).x(1)
    circuit.h(0).h(1)

    print(circuit)

    simulator = Simulator()

    # Multiple iterations increase the probability of finding target
    print("\nOne Grover iteration:")
    counts = simulator.measure(circuit, shots=100)
    print_results(counts)

    # Two iterations
    circuit2 = QuantumCircuit(2, name="Quantum Search (2x)")
    circuit2.h(0).h(1)
    for _ in range(2):
        circuit2.z(0).z(1)
        circuit2.h(0).h(1)
        circuit2.x(0).x(1)
        circuit2.cnot(0, 1)
        circuit2.x(0).x(1)
        circuit2.h(0).h(1)

    print("\nTwo Grover iterations:")
    counts = simulator.measure(circuit2, shots=100)
    print_results(counts)
    print(f"Target state |{target_state}> probability increased!")


def example_5_superposition_analysis():
    """
    Analyze superposition using Deutsch-Jozsa-like algorithm
    """
    print("\n" + "="*60)
    print("Example 3.5: Superposition Analysis")
    print("="*60)

    # Create 3-qubit superposition
    circuit = QuantumCircuit(3, name="3-qubit Superposition")
    circuit.h(0).h(1).h(2)

    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)

    print("\nCreateing equal superposition of 8 states:")
    probs = result.get_probabilities()
    for state in sorted(probs.keys()):
        count = int(probs[state] * 8)
        bar = "█" * 5
        print(f"|{state}>: {probs[state]:.4f} (1/8)")

    counts = simulator.measure(circuit, shots=800)
    print_results(counts, "Measurement Results (800 shots)")

    print("\nAll states equally likely (quantum superposition)!")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("QUANTUM APP - Algorithm Examples")
    print("="*60)

    example_1_deutsch_algorithm()
    example_2_hidden_shift()
    example_3_quantum_coin_flip()
    example_4_search_algorithm()
    example_5_superposition_analysis()

    print("\n" + "="*60)
    print("Examples completed!")
    print("="*60)
