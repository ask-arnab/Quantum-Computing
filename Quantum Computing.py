from qiskit import QuantumRegister , ClassicalRegister, Aer, QuantumCircuit
from qiskit.visualization import plot_histogram
import matplotlib
qbits=QuantumRegister(1,name='q');
cbits=ClassicalRegister(1,name='c');
quantum_circuit=QuantumCircuit(qbits,cbits);
print(quantum_circuit)
quantum_circuit.draw()
quantum_circuit.draw(output='mpl')
quantum_circuit.h(0)
print(quantum_circuit)
quantum_circuit.draw(output='mpl')
quantum_circuit.measure(0,0)
print(quantum_circuit)
quantum_circuit.draw('mpl')
simulator=Aer.get_backend('aer_simulator')
output=simulator.run(quantum_circuit)
result=output.result()
result
counts=result.get_counts()
counts
plot_histogram(counts)
tqc=QuantumCircuit(2)
tqc.h(0)
tqc.h(1)
tqc.draw('mpl')
tqc.measure_all()
tqc.draw('mpl')
result=simulator.run(tqc).result()
result
counts=result.get_counts()
plot_histogram(counts)