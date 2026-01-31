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
from qiskit.circuit.library import QFT, MCMT
import qiskit.circuit.library as qulib
simulator=Aer.get_backend('aer_simulator')
simstate=Aer.get_backend('statevector_simulator')


#Define Oracle
def oracle(n):
    qc=QuantumCircuit(n)
    qc.x(1)
    qc.ccx(0,1,2)
    qc.x(1)
    
    qc.x([1,2])
    qc.mcx([0,1,2], 3)
    qc.mcx([0,1,2,3], 4)
    qc.x([1,2])
    
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap, [0,3,4,1,2])
    qc.mcx([0,1,3], 4)
    
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap, [0,1,4,2,3])
    qc.mcx([0,1,2,4], 5)
    
    mcswap=qulib.SwapGate().control(4)
    qc.append(mcswap, [0,1,3,5,2,4])
    
    qc.x(5)
    qc.mcx([0,1,2,5], 4)
    qc.mcx([0,1,2,5], 3)
    qc.mcx([0,1,4,5], 2)
    qc.mcx([0,1,4,5], 3)
    qc.x(5)
    qc.x([2,3])
    mcswap=qulib.SwapGate().control(4)
    qc.append(mcswap, [0,1,2,3,4,5])
    qc.x([2,3])
    
    qc.x([3,5])
    qc.mcx([5,4,3], 1)
    qc.mcx([5,4,3], 0)
    qc.x([0,1])
    mcswap=qulib.SwapGate().control(4)
    qc.append(mcswap, [0,1,3,5,4,2])
    qc.x([3,5,0,1])
    
    qc.x([0,1])
    qc.mcx([0,1,4], 2)
    qc.x([0,1])
    
    qc.x(5)
    qc.mcx([0,1,2,4,5], 3)
    qc.mcx([0,1,3,4,5], 2)
    qc.x(5)
    qc.x(2)
    mcswap=qulib.SwapGate().control(4)
    qc.append(mcswap, [0,1,2,3,4,5])
    qc.x(2)
    
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap, [1,2,3,0,5])
    qc.x(0)
    qc.mcx([0,2,3,5], 1)
    qc.x(0)
    
    qc.x(4)
    mcswap=qulib.SwapGate().control(4)
    qc.append(mcswap, [5,4,3,2,1,0])
    qc.x(4)
    qc.x(1)
    qc.mcx([0,1,2,3], 4)
    qc.x(1)
    qc.mcx([5,4,3,0], 2)
    qc.x([1,2])
    qc.mcx([0,1,2,4,5], 3)
    qc.x([1,2])
    
    qc.x([1,3])
    qc.mcx([0,1,2,3,4], 5)
    qc.x(5)
    qc.mcx([0,1,3,4,5], 2)
    qc.x([1,3,5])
    
    qc.x([0,5])
    mcswap=qulib.SwapGate().control(4)
    qc.append(mcswap, [0,5,4,2,1,3])
    qc.x([0,5])
    
    qc.x([0,2,5])
    qc.mcx([0,2,3,4,5], 1)
    qc.x(1)
    qc.mcx([0,1,2,5], 3)
    qc.x(1)
    qc.x([0,2,5])
    
    qc.x([5,3])
    qc.mcx([5,4,3,0,1,], 2)
    qc.x([5,3])
    
    qc.x([1,2,5])
    mcswap=qulib.SwapGate().control(4)
    qc.append(mcswap, [1,2,3,5,0,4])
    qc.x(4)
    qc.mcx([0,1,2,5,4], 3)
    qc.x([1,2,5,4])
    qc.name='Oracle'
    return(qc)

#Define Input
def io(n):
    qc=QuantumCircuit(n)
    qc.x([0,2])
    qc.name='Input'
    return(qc)

#Creating the Quantum Circuit
n=6
qc=QuantumCircuit(n)
qc.append(io(n),range(n))
qc.append(oracle(n),range(n))
qc.measure_all()
fig4=qc.draw(output='mpl')
fig4.savefig('Oracle Check for N=57')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
plot_histogram(counts)