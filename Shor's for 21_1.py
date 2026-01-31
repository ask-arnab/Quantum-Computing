#Shor's Algo for N=21 and base=2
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
#Defining bits
n=5
##ncounts=(2*n+1)
#Defining U1
def U1(n):
    qc=QuantumCircuit(n)
    qc.swap(0, 1)
    qc.swap(0, 2)
    qc.swap(0, 3)
    qc=qc.to_gate()
    qc.name=f"U^{1}mod(21)"
    c_U=qc.control()
    return c_U

#Defining U2
def U2(n):
    qc=QuantumCircuit(n)
    qc.swap(0, 2)
    qc.swap(0, 4)
    qc.x(0)
    qc.ccx(0, 1, 3)
    qc.cx(3, 1)
    qc.x(0)
    qc=qc.to_gate()
    qc.name=f"U^{2}mod(21)"
    c_U=qc.control()
    return c_U

#Defining U4
def U4(n):
    qc=QuantumCircuit(n)
    qc.swap(0, 4)
    qc.swap(0, 2)
    qc.cx(1, 0)
    qc.cx(1, 3)
    qc.ccx(0, 4, 1)
    qc.ccx(0, 4, 3)
    qc=qc.to_gate()
    qc.name=f"U^{4}mod(21)"
    c_U=qc.control()
    return c_U

#Defining U8
def U8(n):
    qc=QuantumCircuit(n)
    qc.swap(0, 2)
    qc.swap(0, 4)
    qc.x(0)
    qc.ccx(0, 1, 3)
    qc.cx(3, 1)
    qc.x(0)
    qc=qc.to_gate()
    qc.name=f"U^{8}mod(21)"
    c_U=qc.control()
    return c_U

#Defining U16
def U16(n):
    qc=QuantumCircuit(n)
    qc.swap(0, 4)
    qc.swap(0, 2)
    qc.cx(1, 0)
    qc.cx(1, 3)
    qc=qc.to_gate()
    qc.name=f"U^{16}mod(21)"
    c_U=qc.control()
    return c_U

qc=QuantumCircuit(2*n,n)
for i in range(n):
    qc.h(i)
qc.x(n)
qc.draw(output='mpl')
#Appling U1
qc.append(U1(5),
          [0]+[i+n for i in range(5)])
qc.draw(output='mpl')
#Appling U2
qc.append(U2(5),
          [1]+[i+n for i in range(5)])
#Appling U4
qc.append(U4(5),
          [2]+[i+n for i in range(5)])
#Appling U8
qc.append(U8(5),
          [3]+[i+n for i in range(5)])
#Appling U16
qc.append(U16(5),
          [4]+[i+n for i in range(5)])
qc.draw(output='mpl')

#Appling IQFT
qft=QFT(n,do_swaps=True,inverse=True)
qc.append(qft,range(n))
qc.draw(output='mpl')

#Measure
qc.measure(range(n), range(n))
qc.draw(output='mpl')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
plot_histogram(counts)

#Printing as column
df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Counts'])
print(df_counts)

#Continued Fraction
#Using Continued Fraction for determining the phase
phi=(5,32)
coeffi=list(ct.continued_fraction(phi))
convergents=list(ct.convergents(phi))
print("cont frac of phi:",coeffi)
print("Convergents:",convergents)

#Finding Prime Factors
import math
a=2
N1=(a**3)+1
N2=(a**3)-1
prime1=math.gcd(N1, 21)
prime2=math.gcd(N2, 21)
print(f"Prime factors for 21 is {prime1},{prime2}")
print("Job Done!")