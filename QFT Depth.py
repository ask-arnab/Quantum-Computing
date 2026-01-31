from qiskit import QuantumCircuit
from qiskit.circuit.library import QFT

# Number of qubits
n = 4

# Create a QFT circuit
qft_circuit = QFT(n)

# Decompose the circuit to fundamental gates
decomposed_circuit = qft_circuit.decompose()

# Print the original and decomposed circuits
print("Original QFT circuit:")
print(qft_circuit)

print("\nDecomposed QFT circuit:")
print(decomposed_circuit)

# Get the depth of the decomposed circuit
depth = decomposed_circuit.depth()
print(f"\nDepth of the decomposed QFT circuit: {depth}")
