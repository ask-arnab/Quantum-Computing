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
n=6
#Defining U1
def U1(n):
    qc=QuantumCircuit(n)
    qc.cx(0,1)
    qc.cx(0,2)
     
    qc.x(1)
    qc.cx(1,0)
    qc.cx(1,4)
    qc.x(1)
     
    qc.x(1)
    qc.ccx(0,1,2)
    qc.ccx(0,1,3)
    qc.x(1)
     
    qc.x(2)
    qc.ccx(0,2,1)
    qc.ccx(0,2,4)
    qc.x(2)
     
    qc.ccx(3,1,0)
    qc.ccx(1,3,2)
    qc.ccx(1,3,4)
    qc.ccx(4,2,0)
    qc.ccx(4,2,1)
    qc.ccx(2,4,3)
     
    qc.x(0)
    qc.x(1)
    qc.mcx([0,1,2],4)
    qc.x(0)
    qc.x(1)
     
    qc=qc.to_gate()
    qc.name=f"U^{1}mod(33)"
    c_U=qc.control()
    return c_U

#Defining U2
def U2(n):
    qc=QuantumCircuit(n)
    qc.swap(0,4)
     
    qc.cx(0,3)
    qc.cx(0,4)
     
    qc.x(3)
    qc.ccx(0,3,2)
    qc.x(3)
    qc.cx(2,0)
     
    qc.ccx(0,2,1)
    qc.ccx(0,2,3)
    qc.ccx(0,2,4)
    qc.x(3)
    qc.ccx(0,3,1)
    qc.x(3)
     
    qc=qc.to_gate()
    qc.name=f"U^{2}mod(33)"
    c_U=qc.control()
    return c_U

#Defining U4
def U4(n):
    qc=QuantumCircuit(n)
    qc.cx(0,3)
    qc.cx(0,4)
     
    qc.x(4)
    qc.ccx(0, 4, 1)
    qc.ccx(0, 4, 2)
    qc.ccx(0, 4, 3)
    qc.x(4)
     
    qc.ccx(0,1,4)
    qc.cswap(0, 3, 4)
    qc.x(3)
    qc.ccx(4, 3, 0)
    qc.x(3)
     
    qc.x(3)
    qc.mcx([4,3,0],2)
    qc.x(3)
     
    qc.x(1)
    qc.ccx(2, 1, 0)
    qc.ccx(1, 2, 4)
    qc.x(1)
     
    qc.x(3)
    qc.ccx(0, 3, 2)
    qc.ccx(0, 3, 4)
    qc.x(3)
    qc=qc.to_gate() 
    qc.name=f"U^{4}mod(33)"
    c_U=qc.control()
    return c_U

#Defining U8
def U8(n):
    qc=QuantumCircuit(n)
    for i in range(4):
        qc.cx(0, i+1)
     
    qc.x(4)
    qc.cswap(4, 2, 0)
    qc.x(4)
     
    qc.x(1)
    qc.ccx(0, 1, 3)
    qc.ccx(0, 1, 4)
    qc.x(1)
    qc.x(3)
    qc.ccx(0, 3, 4)
    qc.ccx(0, 3, 1)
    qc.ccx(0, 3, 2)
    qc.x(3)
     
    qc.x(3)
    qc.ccx(4, 3, 0)
    qc.x(3)
    qc.x(3)
    qc.ccx(0, 3, 4)
    qc.x(3)
    qc=qc.to_gate()
    qc.name=f"U^{8}mod(33)"
    c_U=qc.control()
    return c_U

#Defining U16
def U16(n):
    qc=QuantumCircuit(n)
    qc.swap(0, 1)
     
    qc.swap(0, 4)
     
    for i in  range(4):
        qc.cx(0, i+1)
     
    qc.x(1)
    qc.ccx(0, 1, 4)
    qc.ccx(0, 1, 3)
    qc.x(1)
     
    qc.x(2)
    qc.x(3)
    qc.mcx([3,2,0], 1)
    qc.mcx([0,2,3], 4)
    qc.x(2)
    qc.x(3)
    qc=qc.to_gate()
    qc.name=f"U^{16}mod(33)"
    c_U=qc.control()
    return c_U

#Defining U32
def U32(n):
    qc=QuantumCircuit(n)
    qc.swap(0,4)
     
    qc.cx(0, 3)
    qc.cx(0, 4)
     
    qc.x(3)
    qc.ccx(3, 0, 2)
    qc.cx(2, 0)
    qc.x(3)
     
    qc.ccx(0, 2, 1)
    qc.ccx(0, 2, 3)
    qc.ccx(0, 2, 4)
    qc.x(3)
    qc.ccx(0, 3, 1)
    qc.x(3)
    qc=qc.to_gate()
    qc.name=f"U^{32}mod(33)"
    c_U=qc.control()
    return c_U

#Implementing on Ckt.
qc=QuantumCircuit(2*n,n)
for i in range(n):
    qc.h(i)
qc.x(n)
qc.draw(output='mpl')
#Appling U1
qc.append(U1(6),
          [0]+[i+n for i in range(6)])
qc.draw(output='mpl')
#Appling U2
qc.append(U2(6),
          [1]+[i+n for i in range(6)])
#Appling U4
qc.append(U4(6),
          [2]+[i+n for i in range(6)])
#Appling U8
qc.append(U8(6),
          [3]+[i+n for i in range(6)])
#Appling U16
qc.append(U16(6),
          [4]+[i+n for i in range(6)])

#Appling U32
qc.append(U32(6),
          [5]+[i+n for i in range(6)])
qc.draw(output='mpl')

#Appling IQFT
qft=QFT(n,do_swaps=True,inverse=True)
qc.append(qft,range(n))
qc.draw(output='mpl')

#Measuring bits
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
phi=(58,64)
coeffi=list(ct.continued_fraction(phi))
convergents=list(ct.convergents(phi))
print("cont frac of phi:",coeffi)
print("Convergents:",convergents)

#Finding Prime Factors
import math
a=7
N1=(a**5)+1
N2=(a**5)-1
prime1=math.gcd(N1, 33)
prime2=math.gcd(N2, 33)
print(f"Prime factors for 33 is {prime1},{prime2}")
print("Job Done!")