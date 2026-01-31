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
    for k in range(5):
        qc.swap(0, k+1)
    qc.x(1)
    qc.ccx(0,1,2)
    qc.mcx([0,1,2], 3)
    qc.mcx([0,1,2,3], 4)
    qc.x(1)

    qc.mcx([5,4,3,1], 0)
    qc.mcx([5,4,3,1], 2)
    qc.mcx([0,1,2,4,5], 3)
    qc.mcx([0,1,2,4], 5)

    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap, [3,2,1,0,5])
    qc.mcx([0,1,3], 2)

    qc.x(4)
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap, [2,3,4,5,0])
    qc.x(1)
    qc.mcx([0,1,3,4], 2)
    qc.x([1,4])

    qc.x([3,4])
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap, [2,3,4,0,5])
    qc.mcx([0,3,4], 2)
    qc.x([3,4])
    qc.name='Oracle'
    return(qc)

#Define Input
def io(n):
    qc=QuantumCircuit(n)
    qc.x([5])
    qc.name='Input'
    return(qc)

#Creating the Quantum Circuit
n=6
qc=QuantumCircuit(n)
qc.append(io(n),range(n))
qc.append(oracle(n),range(n))
qc.measure_all()
#fig3=qc.draw(output='mpl')
#fig3.savefig('Oracle Check for N=35')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
plot_histogram(counts)