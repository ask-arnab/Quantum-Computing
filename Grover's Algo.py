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
simulator=Aer.get_backend('aer_simulator')
simstate=Aer.get_backend('statevector_simulator')
#let's try to find the state |11>
def state_prep(n):
    qc=QuantumCircuit(n)
    for i in range (n):
        qc.h(i)
    qc.name="State Preparation"
    return(qc)

#Oracle
def oracle(n):
    qc=QuantumCircuit(n)
    qc.cz(0, n-1)
    qc.name="Oracle"
    return(qc)
#Diffusion Operator

def diffusion(n):
    qc=QuantumCircuit(n)
    for i in range (n):
        qc.h(i)
        qc.z(i)
        if(i==0):
            qc.cz(i, i+1)
        qc.h(i)
    qc.name="Diffusion Operator"
    return(qc)

n=2;
qc=QuantumCircuit(n);
qc.append(state_prep(n),range(n))
qc.append(oracle(n),range(n))
qc.append(diffusion(n),range(n))
qc.append(oracle(n),range(n))
qc.append(diffusion(n),range(n))
qc.draw(output='mpl')
qc.measure_all()
qc.draw(output='mpl')
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
print(counts)
plot_histogram(counts)

#qasm_sim = Aer.get_backend('qasm_simulator')
#result = qasm_sim.run(qc).result()
#counts = result.get_counts()
#plot_histogram(counts)