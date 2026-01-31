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

#Defining Oracle
def oracle(n):
    qc=QuantumCircuit(n)
    for i in range(7):
        qc.swap(0,i+1)
        qc.barrier()
    qc.cx(0,3)
    qc.barrier()
    qc.x(1)
    qc.mcx([0,1,6], 4)
    qc.x(1)
    qc.barrier()
    qc.x(1)
    qc.mcx([0,1,2], 4)
    qc.x(1)
    qc.barrier()
    qc.x(1)
    qc.mcx([0,1,2,5], 4)
    qc.x(1)
    qc.barrier()
    qc.x(3)
    for j in reversed(range(3)):
        qc.mcx([0,1,2,3], j+4)
    qc.x(3)
    qc.x(3)
    for k in reversed(range(2)):
        qc.mcx([0,1,2,3,4], k+5)
    qc.x(3)
    qc.barrier()
    qc.x([1,6])
    qc.mcx([0,1,6,7], 5)
    qc.mcx([0,1,6,7], 4)
    qc.x([1,6])
    qc.barrier()
    qc.x([1,2,3,4])
    qc.mcx([0,1,2,3,4,7], 6)
    qc.x([1,2,3,4])
    qc.barrier()
    qc.x([0,1,2])
    qc.mcx([0,1,2,3,7], 4)
    qc.mcx([0,1,2,3,7], 5)
    qc.mcx([0,1,2,3,7], 6)
    qc.x([0,1,2])
    qc.barrier()
    qc.x([1,2,4,6])
    qc.mcx([7,6,4,3,2,1], 0)
    qc.x([1,2,4,6])
    qc.barrier()
    qc.x([1,2,6])
    qc.mcx([0,1,2,6,7], 3)
    qc.x([1,2,6])
    qc.barrier()
    qc.x([1,2,3,4,5,6])
    qc.mcx([0,1,2,3,4,5,6], 7)
    qc.x([1,2,3,4,5,6])
    qc.barrier()
    qc.name='Oracle'
    return(qc)

#Defining Input
def io(n):
    qc=QuantumCircuit(n)
    qc.x([2,3,4,5,6])
    qc.name='Input'
    return(qc)

#Implementing in the Ckt.
n=9
qc=QuantumCircuit(n,n)
qc.append(io(n),range(n))
qc.append(oracle(n),range(n))

#Visualization
qc.draw(output='mpl')

#Measuring the Ckt.
qc.measure(range(n), range(n))
fig4=qc.draw(output='mpl')
fig4.savefig('Oracle check for N=247')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
plot_histogram(counts)