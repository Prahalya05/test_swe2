"""
Quantum App - Main Entry Point
A small quantum computing framework
"""
import sys
from quantum_app import QuantumCircuit, Simulator
from quantum_app.utils import (
    print_results,
    create_bell_pair,
    create_ghz_state,
    create_superposition,
)


def print_menu():
    """Print the main menu"""
    print("\n" + "="*60)
    print("QUANTUM APP - Quantum Computing Framework")
    print("="*60)
    print("\n1. Basic Gates Demo")
    print("2. Bell Pair (Entanglement)")
    print("3. GHZ State (3-qubit Entanglement)")
    print("4. Superposition")
    print("5. Run Tests")
    print("6. Exit")
    print("\n" + "="*60)


def demo_basic_gates():
    """Demonstrate basic quantum gates"""
    print("\n" + "="*60)
    print("BASIC GATES DEMO")
    print("="*60)

    simulator = Simulator()

    # Demo 1: Hadamard
    print("\n1. Hadamard Gate (Superposition)")
    circuit1 = QuantumCircuit(1, name="Hadamard")
    circuit1.h(0)
    counts = simulator.measure(circuit1, shots=1000)
    print_results(counts)

    # Demo 2: Pauli-X
    print("\n2. Pauli-X Gate (NOT)")
    circuit2 = QuantumCircuit(1, name="Pauli-X")
    circuit2.x(0)
    counts = simulator.measure(circuit2, shots=100)
    print_results(counts)

    # Demo 3: Double Hadamard
    print("\n3. Double Hadamard (should return to |0>)")
    circuit3 = QuantumCircuit(1, name="H-H")
    circuit3.h(0).h(0)
    counts = simulator.measure(circuit3, shots=100)
    print_results(counts)

    # Demo 4: X-H-X
    print("\n4. X-H-X sequence")
    circuit4 = QuantumCircuit(1, name="X-H-X")
    circuit4.x(0).h(0).x(0)
    result = simulator.execute(circuit4)
    result.print_state()


def demo_bell_pair():
    """Demonstrate Bell pair entanglement"""
    print("\n" + "="*60)
    print("BELL PAIR DEMO")
    print("="*60)

    circuit = create_bell_pair()
    print("\nBell pair circuit (Φ+):")
    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)

    print("\nQuantum state (superposition of |00> and |11>):")
    result.print_state()

    counts = simulator.measure(circuit, shots=1000)
    print_results(counts, "Measurement Results")
    print("\nNotice: Qubits are correlated - when you measure one,")
    print("you instantly know the value of the other (entanglement)!")


def demo_ghz_state():
    """Demonstrate GHZ state entanglement"""
    print("\n" + "="*60)
    print("GHZ STATE DEMO (3-qubit Entanglement)")
    print("="*60)

    circuit = create_ghz_state(3)
    print("\nGHZ state circuit:")
    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)

    print("\nQuantum state (superposition of |000> and |111>):")
    result.print_state()

    counts = simulator.measure(circuit, shots=1000)
    print_results(counts, "Measurement Results")
    print("\nNotice: All three qubits are correlated!")
    print("When measured, they're either all 0 or all 1.")


def demo_superposition():
    """Demonstrate superposition of all states"""
    print("\n" + "="*60)
    print("SUPERPOSITION DEMO")
    print("="*60)

    circuit = create_superposition(2)
    print("\nSuperposition circuit (2 qubits):")
    print(circuit)

    simulator = Simulator()
    result = simulator.execute(circuit)

    print("\nQuantum state (equal superposition of all 4 states):")
    probs = result.get_probabilities()
    for state in sorted(probs.keys()):
        print(f"|{state}>: {probs[state]:.4f} (25%)")

    counts = simulator.measure(circuit, shots=400)
    print_results(counts, "Measurement Results")
    print("\nNotice: All states are equally likely!")


def run_tests():
    """Run unit tests"""
    print("\n" + "="*60)
    print("RUNNING TESTS")
    print("="*60)

    import unittest

    # Discover and run tests
    loader = unittest.TestLoader()
    suite = loader.discover("tests", pattern="test_*.py")
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result.wasSuccessful()


def main():
    """Main application loop"""
    print("\n" + "="*60)
    print("Welcome to Quantum App!")
    print("A small quantum computing framework")
    print("="*60)

    while True:
        print_menu()
        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            demo_basic_gates()
        elif choice == "2":
            demo_bell_pair()
        elif choice == "3":
            demo_ghz_state()
        elif choice == "4":
            demo_superposition()
        elif choice == "5":
            success = run_tests()
            if success:
                print("\n✓ All tests passed!")
            else:
                print("\n✗ Some tests failed!")
        elif choice == "6":
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print("\nInvalid option. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
