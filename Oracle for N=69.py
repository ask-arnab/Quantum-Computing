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
    qc.swap(0,2)
    qc.barrier()
    qc.swap(0,4)
    qc.barrier()
    qc.x([2,4])
    mcswap=qulib.SwapGate().control(2)
    qc.append(mcswap,[2,4,0,6])
    qc.x([2,4])
    qc.barrier()
    qc.cx(0,4)
    qc.ccx(0,4,5)
    qc.barrier()
    qc.mcx([0,2,4], 5)
    qc.mcx([0,2,4,5], 3)
    qc.mcx([5,4,3], 2)
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap,[5,4,3,0,1])
    qc.barrier()
    qc.x([2,4])
    qc.mcx([1,2,3,4], 5)
    qc.mcx([1,2,3,4], 6)
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap,[2,3,4,0,1])
    qc.x([2,4])
    qc.x([1,2])
    qc.mcx([0,1,2,3], 4)
    qc.x([1,2])
    qc.barrier()
    qc.mcx([0,2,3,4], 1)
    qc.barrier()
    mcswap=qulib.SwapGate().control(3)
    qc.append(mcswap,[0,1,2,3,4])
    qc.x(3)
    qc.mcx([0,1,2,3,4], 5)
    qc.x(3)
    qc.barrier()
    qc.x(4)
    mcswap=qulib.SwapGate().control(4)
    qc.append(mcswap,[0,2,4,5,1,3])
    qc.x(4)
    qc.x(1)
    qc.mcx([0,1,2,3], 5)
    qc.x(1)
    qc.barrier()
    qc.x([0,1])
    qc.mcx([0,1,2,3,4], 5)
    qc.mcx([5,4,2,0,1], 3)
    qc.x([0,1])
    qc.barrier()
    qc.x([1,2,3,4])
    qc.mcx([0,1,2,3,4], 5)
    qc.x([1,2,3,4])
    qc.barrier()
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
fig4=qc.draw(output='mpl')
fig4.savefig('Oracle Check for N=69')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
plot_histogram(counts)