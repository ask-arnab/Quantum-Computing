import math as mt
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import plot_histogram
import matplotlib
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
import qiskit.circuit.library as qulib
simulator = Aer.get_backend('aer_simulator')
simstate = Aer.get_backend('statevector_simulator')
#Defining bits
n=3

#Control gate
def control(y_qubits,z_qubits,n):
    qc=QuantumCircuit(y_qubits*2)
    a=1
    for i in range(y_qubits):
        for j in range(z_qubits):
            theta=a*(np.pi/(2**j))
            revised_theta=(2**n)*theta
            if((i+j+z_qubits)>(y_qubits+z_qubits-1)):
                break
            else:
                qc.cp(theta,i,i+j+z_qubits)
    qc=qc.to_gate()
    qc.name=f"$ADD(2^{n}a)$"
    c_U=qc.control()
    return(c_U)

#Defining Addar b
def add_b(y_qubits,z_qubits):
    qc=QuantumCircuit(y_qubits*2)
    b=1
    for i in range(y_qubits):
        for j in range(z_qubits):
            theta=b*(np.pi/(2**j))
            if((i+j+z_qubits)>(y_qubits+z_qubits-1)):
                break
            else:
                qc.cp(theta,i,i+j+z_qubits)
    qc.name="$ADD(b)$"
    return(qc)

#Defining Addar C
def add_c(y_qubits,z_qubits):
    qc=QuantumCircuit(y_qubits*2)
    c=1
    for i in range(y_qubits):
        for j in range(z_qubits):
            theta=c*(np.pi/(2**j))
            if((i+j+z_qubits)>(y_qubits+z_qubits-1)):
                break
            else:
                qc.cp(theta,i,i+j+z_qubits)
    qc.name="$ADD(c)$"
    return(qc)

#Defining QMA
def QMA(n):
    qc=QuantumCircuit(3*n)
    for q in range(n):
        qc.append(control(n,n,q),
              [q]+[i+n for i in range(2*n)])
    qc.append(add_b(n,n),range(2*n))
    qc.append(add_c(n, n),range(n,3*n))
    d=1
    for i in range(n):
        theta=d*np.pi/(2**i)
        qc.p(theta,qubit=i+3)
    qc.name='QMA'
    return(qc)

qc=QuantumCircuit(3*n,3*n)
qc.draw(output='mpl')
#qc1=qc.decompose()
#qc1.draw(output='mpl')

#Defining QNMA
def QNMA(n):
    qc=QuantumCircuit(3*n)
    qc.append(QMA(n),range(3*n))
    qc=qc.inverse()
    qc.name='QNMA'
    return(qc)

#Giving I/P
qc.x([6,8])

#Making the Ckt.
for i in range(2*n):
    qc.h(i)
qc.barrier(label='WH Transformation')
from qiskit.circuit.library import QFT
qft=QFT(n,do_swaps=True,inverse=False)
iqft=QFT(n,do_swaps=True,inverse=True)
#qc.draw(output='mpl')
for i in range(4):
        
    #Deploying QFT
    qc.append(qft,list(range(2*n,3*n)))
    
    #Deploying QNMA
    qc.append(QNMA(n),range(3*n))
    qc.barrier(label='ORACLE')
    
    #Deploying IQFT
    qc.append(iqft,list(range(2*n,3*n)))
    qc.x(list(range(2*n,3*n)))
    qc.mcp(np.pi, list(range(2*n+1,3*n)), 2*n)
    qc.x(list(range(2*n,3*n)))
    qc.append(qft,list(range(2*n,3*n)))
    qc.barrier(label='ORACLE')
    
    #Deploying QMA
    qc.append(QMA(n),range(3*n))
    qc.append(iqft,list(range(2*n,3*n)))
    
    qc.barrier(label='Diffusior')
    #Deploying DIFF
    for i in range(2*n):
        qc.ry(np.pi, i)
    qc.mcp(np.pi,list(range(0,2*n-1)),(2*n-1))
    for i in range(2*n):
        qc.ry(-np.pi, i)
    qc.barrier(label='step')
#Measurement
qc.barrier(label='Measure')
qc.measure(range(2*n), range(2*n))
#Drawing
#fig1=qc.draw(output='mpl')
#fig1.savefig("Grover's Ckt.",bbox_inches='tight', dpi=1080)

#Simulate the ckt.
simulator = Aer.get_backend('aer_simulator')
tqc = transpile(qc, simulator)
counts = simulator.run(tqc).result().get_counts()
time = simulator.run(tqc).result().time_taken
#fig2=plot_histogram(counts)
#fig2.savefig("Histogram",bbox_inches='tight', dpi=1080)

# Printing as column
df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Counts'])
# rint(df_counts)
pd.set_option('display.max_rows', None)
print(df_counts)
df_counts.sort_values(by='Counts')
