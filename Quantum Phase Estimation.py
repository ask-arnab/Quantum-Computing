from qiskit import QuantumRegister, ClassicalRegister,QuantumCircuit;
from qiskit.visualization import plot_histogram;
import matplotlib;
import numpy as np
from qiskit.visualization import plot_bloch_multivector
from qiskit.visualization import plot_state_city
from qiskit.visualization import plot_state_qsphere
from qiskit_aer import Aer
from qiskit import transpile
from qiskit.primitives import Sampler
from qiskit.circuit.library import QFT
from qiskit import assemble
simulator=Aer.get_backend('aer_simulator')
simstate=Aer.get_backend('statevector_simulator')

n=4

# Creating i/o
qc=QuantumCircuit(n,n-1)
for i in range(n-1):
        qc.h(i)
qc.x(3)
pi=np.pi
for i in range(n-1):
    qc.CU1(pi*(2**(n-1-i)), i, n-1)
qc.draw(output='mpl')
#doing IQFT
qft = QFT(n-1, do_swaps=True, inverse=True)
qc.append(qft,range(n-1))
qc.draw(output='mpl')
qc.measure(range(n-1), range(n-1))
qc.draw(output='mpl')
#Run the Ckt.
aer_sim = Aer.get_backend('aer_simulator')
shots = 2048
t_qpe = transpile(qc, aer_sim)
qobj = assemble(t_qpe, shots=shots)
results = aer_sim.run(qobj).result()
answer = results.get_counts()
plot_histogram(answer)
