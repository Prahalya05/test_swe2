# Quantum App - A Small Quantum Computing Framework

A lightweight quantum computing library inspired by Qiskit, designed for learning and experimenting with quantum algorithms and operations.

## Features

- **Quantum Gates**: Pauli gates (X, Y, Z), Hadamard, Phase gates (S, T), CNOT, SWAP
- **Quantum Circuits**: Build and manipulate quantum circuits
- **Quantum Simulator**: Simulate quantum circuits and get measurement results
- **Quantum States**: Work with superposition and entanglement
- **Example Algorithms**: Bell pairs, GHZ states, Grover-like search, Deutsch algorithm

## Project Structure

```
quantum_app/
├── __init__.py          # Package initialization
├── gates.py             # Quantum gate implementations
├── circuit.py           # Quantum circuit class
├── simulator.py         # Quantum circuit simulator
└── utils.py             # Utility functions

examples/
├── basic_example.py     # Basic quantum gates
├── entanglement_example.py  # Bell pairs, GHZ states
└── algorithms_example.py    # Quantum algorithms

tests/
└── test_quantum.py      # Unit tests

main.py                 # Interactive application
requirements.txt        # Python dependencies
README.md              # This file
```

## Installation

1. Clone the repository (or navigate to the directory)
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Interactive Application

Run the interactive menu:
```bash
python main.py
```

### Basic Example

```python
from quantum_app import QuantumCircuit, Simulator
from quantum_app.utils import print_results

# Create a circuit
circuit = QuantumCircuit(2, name="Bell Pair")
circuit.h(0).cnot(0, 1)  # Create entanglement

# Simulate
simulator = Simulator()
counts = simulator.measure(circuit, shots=1000)

# View results
print_results(counts)
```

### Available Gates

#### Single-Qubit Gates
- **H(qubit)**: Hadamard - creates superposition
- **X(qubit)**: Pauli-X - bit flip
- **Y(qubit)**: Pauli-Y - bit and phase flip
- **Z(qubit)**: Pauli-Z - phase flip
- **S(qubit)**: S gate - π/2 phase
- **T(qubit)**: T gate - π/4 phase

#### Multi-Qubit Gates
- **CNOT(control, target)**: Controlled-NOT
- **SWAP(qubit1, qubit2)**: Swap qubits

### Example Programs

#### 1. Basic Gates
```python
from quantum_app import QuantumCircuit, Simulator

circuit = QuantumCircuit(1)
circuit.h(0)  # Superposition

simulator = Simulator()
result = simulator.execute(circuit)
result.print_state()
```

#### 2. Bell Pair (Entanglement)
```python
from quantum_app.utils import create_bell_pair, print_results

circuit = create_bell_pair()
simulator = Simulator()
counts = simulator.measure(circuit, shots=100)
print_results(counts)
# Output: Only |00> and |11> appear
```

#### 3. GHZ State (3-qubit Entanglement)
```python
from quantum_app.utils import create_ghz_state, print_results

circuit = create_ghz_state(3)
simulator = Simulator()
counts = simulator.measure(circuit, shots=100)
print_results(counts)
# Output: Only |000> and |111> appear
```

#### 4. Superposition
```python
from quantum_app.utils import create_superposition, print_results

circuit = create_superposition(2)  # 2 qubits
simulator = Simulator()
counts = simulator.measure(circuit, shots=400)
print_results(counts)
# Output: All 4 states equally likely
```

## Quantum Concepts

### Superposition
A quantum system can exist in multiple states simultaneously. The Hadamard gate creates superposition:
- H|0⟩ = (|0⟩ + |1⟩)/√2

### Entanglement
Two or more qubits become correlated. Measuring one instantly affects the other:
- Bell pair: H₀ CNOT₀,₁ |00⟩ = (|00⟩ + |11⟩)/√2

### Measurement
Measuring a quantum state collapses it to a classical value with given probabilities.

## Running Tests

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Or from the interactive menu, select option 5.

## Example Output

### Bell Pair Measurement
```
==================================================
Measurement Results
==================================================
|00> :  508 ( 50.80%) ████████████████
|11> :  492 ( 49.20%) ████████████████
==================================================
```

### Superposition Measurement
```
==================================================
Measurement Results
==================================================
|00> :  104 ( 26.00%) ████████
|01> :   95 ( 23.75%) ███████
|10> :  105 ( 26.25%) ████████
|11> :   96 ( 24.00%) ███████
==================================================
```

## Simulation Capabilities

- **State Vector Simulation**: Tracks full quantum state
- **Probabilistic Measurement**: Returns measurement statistics
- **Support for 1-3+ qubits**: Scalable to reasonable sizes
- **Exact Simulation**: No noise or decoherence

## Limitations

- This is an educationalimplementation, not optimized for performance
- Limited to small circuits (2-8 qubits practically due to state vector size)
- No error correction or noise models
- Simplified implementations of complex algorithms

## Quantum Operations Explained

### X Gate (Pauli-X)
```
Matrix: [0 1]
        [1 0]
Effect: |0⟩ → |1⟩, |1⟩ → |0⟩
```

### H Gate (Hadamard)
```
Matrix: (1/√2)[1  1]
              [1 -1]
Effect: Creates equal superposition
```

### CNOT Gate (Controlled-NOT)
```
Flips target qubit if control qubit is |1⟩
Creates entanglement when combined with H gate
```

## Algorithms Included

1. **Deutsch Algorithm**: Determines if a function is constant or balanced
2. **Simon's Algorithm**: Simple pattern finding
3. **Grover Search**: Database search amplification
4. **Bell State Preparation**: Quantum entanglement
5. **GHZ State**: Multipartite entanglement

## Further Reading

- Quantum Computing: An Applied Approach by Jack Hidary
- "Qiskit" GitHub: https://github.com/Qiskit/qiskit
- IBM Quantum: https://quantum-computing.ibm.com/

## License

MIT License

## Author

Created as an educational quantum computing framework.

---

**Enjoy exploring quantum computing!** 🎉
