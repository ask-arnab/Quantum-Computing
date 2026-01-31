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
    for i in range(6):
         qc.swap(0,i+1)
         
    qc.cx(0,2)
    qc.cx(0,5)
     
    qc.ccx(0,4,3)
     
    mcswap=qulib.SwapGate().control(2)
    qc.append(mcswap,[1,4,0,6])
    qc.append(mcswap,[1,4,5,2])
     
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap,[2,3,4,6,0])
     
    qc.x([1,5])
    qc.mcx([0,1,5], 2)
    qc.mcx([0,1,5], 3)
    qc.mcx([0,1,5], 4)
    qc.x([1,5])
    qc.name='Oracle'
    return(qc)

#Define Input
def io(n):
    qc=QuantumCircuit(n)
    qc.x([6])
    qc.name='Input'
    return(qc)

#Creating the Quantum Circuit
n=7
qc=QuantumCircuit(n)
qc.append(io(n),range(n))
qc.append(oracle(n),range(n))
qc.measure_all()
fig3=qc.draw(output='mpl')
fig3.savefig('Oracle Check for N=91')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
plot_histogram(counts)