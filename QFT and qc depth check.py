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
from qiskit.circuit.library import QFT
simulator=Aer.get_backend('aer_simulator')
simstate=Aer.get_backend('statevector_simulator')

n=9
qc=QuantumCircuit(2*n)
qft=QFT(n)
#qc.draw(output='mpl')
qc1=qft.decompose()
for i in range(n):
    qc.h(i)
qc.x(n)
qc.append(qc1,range(n))
qc1=qc.decompose()
#print(qc1)
qc1.draw(output='mpl')
qc1.depth()
