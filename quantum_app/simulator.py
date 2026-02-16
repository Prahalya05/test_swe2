"""
Quantum Simulator - simulates quantum circuits
"""
import numpy as np
from itertools import product


class Simulator:
    """A quantum simulator that executes circuits"""

    def __init__(self):
        self.state = None
        self.num_qubits = 0

    def _initialize_state(self, num_qubits):
        """Initialize quantum state to |0...0>"""
        self.num_qubits = num_qubits
        state_size = 2**num_qubits
        self.state = np.zeros(state_size, dtype=complex)
        self.state[0] = 1.0  # Start in |0...0> state

    def _get_single_qubit_operator(self, gate_matrix, target_qubit, num_qubits):
        """Build full operator for single-qubit gate"""
        operator = 1
        for i in range(num_qubits):
            if i == target_qubit:
                operator = np.kron(operator, gate_matrix)
            else:
                I = np.array([[1, 0], [0, 1]], dtype=complex)
                operator = np.kron(operator, I)
        return operator

    def _apply_single_qubit_gate(self, gate, num_qubits):
        """Apply a single-qubit gate"""
        target = gate.qubits[0]
        matrix = gate.get_matrix()
        operator = self._get_single_qubit_operator(matrix, target, num_qubits)
        self.state = operator @ self.state

    def _apply_cnot_gate(self, gate, num_qubits):
        """Apply CNOT gate"""
        control = gate.control
        target = gate.target

        # Create CNOT operator
        size = 2**num_qubits
        cnot_matrix = np.eye(size, dtype=complex)

        # Iterate through basis states
        for i in range(size):
            # Check if control qubit is 1
            if (i >> (num_qubits - control - 1)) & 1:
                # Flip target qubit
                j = i ^ (1 << (num_qubits - target - 1))
                # Swap rows and columns
                cnot_matrix[[i, j]] = cnot_matrix[[j, i]]

        self.state = cnot_matrix @ self.state

    def _apply_swap_gate(self, gate, num_qubits):
        """Apply SWAP gate"""
        qubit1 = gate.qubit1
        qubit2 = gate.qubit2

        # Create SWAP operator
        size = 2**num_qubits
        swap_matrix = np.eye(size, dtype=complex)

        # Iterate through basis states
        for i in range(size):
            q1_bit = (i >> (num_qubits - qubit1 - 1)) & 1
            q2_bit = (i >> (num_qubits - qubit2 - 1)) & 1

            if q1_bit != q2_bit:
                # Need to swap these states
                j = i ^ (1 << (num_qubits - qubit1 - 1)) ^ (
                    1 << (num_qubits - qubit2 - 1)
                )
                swap_matrix[[i, j]] = swap_matrix[[j, i]]

        self.state = swap_matrix @ self.state

    def execute(self, circuit):
        """
        Execute a quantum circuit
        
        Args:
            circuit: QuantumCircuit to execute
            
        Returns:
            SimulationResult object
        """
        self._initialize_state(circuit.num_qubits)

        # Apply each gate
        for gate in circuit.gates:
            gate_name = gate.name

            if gate_name == "CNOT":
                self._apply_cnot_gate(gate, circuit.num_qubits)
            elif gate_name == "SWAP":
                self._apply_swap_gate(gate, circuit.num_qubits)
            else:
                self._apply_single_qubit_gate(gate, circuit.num_qubits)

        return SimulationResult(self.state, circuit.num_qubits, circuit.measurements)

    def measure(self, circuit, shots=1024):
        """
        Execute circuit and measure qubits
        
        Args:
            circuit: QuantumCircuit to execute
            shots: Number of measurement shots
            
        Returns:
            Dictionary of measurement results
        """
        result = self.execute(circuit)
        return result.measure(shots)


class SimulationResult:
    """Results from circuit simulation"""

    def __init__(self, state, num_qubits, measurements=None):
        self.state = state
        self.num_qubits = num_qubits
        self.measurements = measurements or {}

    def measure(self, shots=1024):
        """
        Measure the quantum state
        
        Args:
            shots: Number of measurement shots
            
        Returns:
            Dictionary with measurement counts
        """
        # Get probabilities
        probabilities = np.abs(self.state) ** 2

        # Generate outcomes based on probabilities
        outcomes = []
        state_size = len(self.state)

        for _ in range(shots):
            # Choose an outcome based on probabilities
            outcome = np.random.choice(state_size, p=probabilities)
            # Convert to binary string
            binary = format(outcome, f"0{self.num_qubits}b")
            outcomes.append(binary)

        # Count outcomes
        counts = {}
        for outcome in outcomes:
            counts[outcome] = counts.get(outcome, 0) + 1

        return counts

    def get_state(self):
        """Get the quantum state"""
        return self.state

    def get_probabilities(self):
        """Get probability distribution"""
        probabilities = {}
        for i, amplitude in enumerate(self.state):
            if abs(amplitude) > 1e-10:
                binary = format(i, f"0{self.num_qubits}b")
                probability = abs(amplitude) ** 2
                probabilities[binary] = probability
        return probabilities

    def print_state(self):
        """Print the quantum state in a readable format"""
        print(f"Quantum State ({self.num_qubits} qubits):")
        print("-" * 40)
        for i, amplitude in enumerate(self.state):
            if abs(amplitude) > 1e-10:
                binary = format(i, f"0{self.num_qubits}b")
                prob = abs(amplitude) ** 2
                phase = np.angle(amplitude)
                print(f"|{binary}>: {amplitude:.4f} (prob: {prob:.4f})")
