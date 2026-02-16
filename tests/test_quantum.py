"""
Unit tests for quantum_app
"""
import unittest
import numpy as np
from quantum_app import QuantumCircuit, Simulator
from quantum_app.gates import (
    HadamardGate,
    PauliXGate,
    PauliYGate,
    PauliZGate,
    CNOTGate,
    SwapGate,
)
from quantum_app.utils import binary_to_decimal, decimal_to_binary


class TestGates(unittest.TestCase):
    """Test quantum gates"""

    def test_hadamard_matrix(self):
        """Test Hadamard gate matrix"""
        h_gate = HadamardGate(0)
        matrix = h_gate.get_matrix()
        expected = np.sqrt(2) / 2 * np.array([[1, 1], [1, -1]], dtype=complex)
        np.testing.assert_array_almost_equal(matrix, expected)

    def test_pauli_x_matrix(self):
        """Test Pauli-X gate matrix"""
        x_gate = PauliXGate(0)
        matrix = x_gate.get_matrix()
        expected = np.array([[0, 1], [1, 0]], dtype=complex)
        np.testing.assert_array_almost_equal(matrix, expected)

    def test_pauli_y_matrix(self):
        """Test Pauli-Y gate matrix"""
        y_gate = PauliYGate(0)
        matrix = y_gate.get_matrix()
        expected = np.array([[0, -1j], [1j, 0]], dtype=complex)
        np.testing.assert_array_almost_equal(matrix, expected)

    def test_pauli_z_matrix(self):
        """Test Pauli-Z gate matrix"""
        z_gate = PauliZGate(0)
        matrix = z_gate.get_matrix()
        expected = np.array([[1, 0], [0, -1]], dtype=complex)
        np.testing.assert_array_almost_equal(matrix, expected)

    def test_cnot_matrix(self):
        """Test CNOT gate matrix"""
        cnot_gate = CNOTGate(0, 1)
        matrix = cnot_gate.get_matrix()
        self.assertEqual(matrix.shape, (4, 4))

    def test_swap_matrix(self):
        """Test SWAP gate matrix"""
        swap_gate = SwapGate(0, 1)
        matrix = swap_gate.get_matrix()
        self.assertEqual(matrix.shape, (4, 4))


class TestCircuit(unittest.TestCase):
    """Test quantum circuit"""

    def test_circuit_creation(self):
        """Test creating a circuit"""
        circuit = QuantumCircuit(3, name="test")
        self.assertEqual(circuit.num_qubits, 3)
        self.assertEqual(circuit.name, "test")
        self.assertEqual(len(circuit.gates), 0)

    def test_single_qubit_gate(self):
        """Test applying single-qubit gates"""
        circuit = QuantumCircuit(2)
        circuit.h(0).x(1).z(0)
        self.assertEqual(len(circuit.gates), 3)

    def test_two_qubit_gate(self):
        """Test applying two-qubit gates"""
        circuit = QuantumCircuit(2)
        circuit.cnot(0, 1).swap(0, 1)
        self.assertEqual(len(circuit.gates), 2)

    def test_invalid_qubit(self):
        """Test error handling for invalid qubits"""
        circuit = QuantumCircuit(2)
        with self.assertRaises(ValueError):
            circuit.h(5)

    def test_same_control_target(self):
        """Test error for CNOT with same control and target"""
        circuit = QuantumCircuit(2)
        with self.assertRaises(ValueError):
            circuit.cnot(0, 0)

    def test_chain_operations(self):
        """Test chaining operations"""
        circuit = (
            QuantumCircuit(3)
            .h(0)
            .h(1)
            .cnot(0, 1)
            .x(2)
            .z(0)
            .swap(1, 2)
        )
        self.assertEqual(len(circuit.gates), 6)


class TestSimulator(unittest.TestCase):
    """Test quantum simulator"""

    def test_single_qubit_h(self):
        """Test Hadamard creates superposition"""
        circuit = QuantumCircuit(1)
        circuit.h(0)

        simulator = Simulator()
        result = simulator.execute(circuit)
        probs = result.get_probabilities()

        # Should have 50% |0> and 50% |1>
        self.assertAlmostEqual(probs.get("|0>", 0), 0.5, places=5)
        self.assertAlmostEqual(probs.get("|1>", 0), 0.5, places=5)

    def test_double_hadamard(self):
        """Test H-H returns to |0>"""
        circuit = QuantumCircuit(1)
        circuit.h(0).h(0)

        simulator = Simulator()
        result = simulator.execute(circuit)
        state = result.get_state()

        # Should be back in |0> state
        self.assertAlmostEqual(abs(state[0]), 1.0, places=5)
        self.assertAlmostEqual(abs(state[1]), 0.0, places=5)

    def test_pauli_x(self):
        """Test Pauli-X flips |0> to |1>"""
        circuit = QuantumCircuit(1)
        circuit.x(0)

        simulator = Simulator()
        result = simulator.execute(circuit)
        probs = result.get_probabilities()

        # Should be |1>
        self.assertAlmostEqual(probs.get("|1>", 0), 1.0, places=5)

    def test_bell_pair(self):
        """Test Bell pair creation"""
        circuit = QuantumCircuit(2)
        circuit.h(0).cnot(0, 1)

        simulator = Simulator()
        result = simulator.execute(circuit)

        # Measure many times
        counts = simulator.measure(circuit, shots=1000)

        # Should only have |00> and |11>
        self.assertIn("00", counts)
        self.assertIn("11", counts)
        self.assertNotIn("01", counts)
        self.assertNotIn("10", counts)

        # Should be roughly 50/50
        self.assertGreater(counts["00"], 400)
        self.assertGreater(counts["11"], 400)

    def test_superposition(self):
        """Test equal superposition"""
        circuit = QuantumCircuit(2)
        circuit.h(0).h(1)

        simulator = Simulator()
        counts = simulator.measure(circuit, shots=1000)

        # Should have all 4 states
        self.assertEqual(len(counts), 4)

        # Each should be roughly 25%
        for state, count in counts.items():
            self.assertGreater(count, 150)
            self.assertLess(count, 350)


class TestUtils(unittest.TestCase):
    """Test utility functions"""

    def test_binary_to_decimal(self):
        """Test binary to decimal conversion"""
        self.assertEqual(binary_to_decimal("00"), 0)
        self.assertEqual(binary_to_decimal("01"), 1)
        self.assertEqual(binary_to_decimal("10"), 2)
        self.assertEqual(binary_to_decimal("11"), 3)

    def test_decimal_to_binary(self):
        """Test decimal to binary conversion"""
        self.assertEqual(decimal_to_binary(0, 2), "00")
        self.assertEqual(decimal_to_binary(1, 2), "01")
        self.assertEqual(decimal_to_binary(2, 2), "10")
        self.assertEqual(decimal_to_binary(3, 2), "11")

    def test_conversion_roundtrip(self):
        """Test conversion roundtrip"""
        for i in range(16):
            binary = decimal_to_binary(i, 4)
            decimal = binary_to_decimal(binary)
            self.assertEqual(decimal, i)


if __name__ == "__main__":
    unittest.main()
