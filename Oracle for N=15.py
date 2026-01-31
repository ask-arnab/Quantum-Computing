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
import pandas as pd
import contfrac as ct
from qiskit import assemble
from qiskit.circuit.library import QFT
simulator=Aer.get_backend('aer_simulator')
simstate=Aer.get_backend('statevector_simulator')

#Define Oracle
def oracle(n):
    qc=QuantumCircuit(n)
    qc.swap(3,2)
    qc.swap(2,1)
    qc.swap(1,0)
    qc.name='Oracle'
    return(qc)

#Define Input
def io(n):
    qc=QuantumCircuit(n)
    qc.x(2)
    qc.name='Input'
    return(qc)

#Creating the Quantum Ckt.
n=4
qc=QuantumCircuit(n,n)
qc.append(io(n),range(n))
qc.append(oracle(n),range(n))
qc.draw(output='mpl')
qc.measure(range(n), range(n))
fig1=qc.draw(output='mpl')
fig1.savefig('Oracle Check for N=15')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
plot_histogram(counts)
print(time)