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

#Defining the Quantum Ckt.
def U(n,power):
    qc=QuantumCircuit(n)
    for iteration in range(power):
        qc.x(1)
        qc.ccx(0,1,2)
        qc.x(1)
        
        qc.x(2)
        qc.ccx(0,2,3)
        qc.ccx(0,2,4)
        qc.x(2)
        
        qc.x(1)
        qc.mcx([0,1,2,3], 5)
        qc.mcx([0,1,2,3], 6)
        qc.x(1)
        
        qc.x(4)
        qc.mcx([6,5,4], 2)
        qc.x(4)
        
        qc.x(1)
        qc.x(3)
        qc.mcx([0,1,2,3,5], 4)
        qc.mcx([0,1,2,3,5], 6)
        qc.x(1)
        qc.x(3)
        
        qc.x(6)
        qc.mcx([6,5,3], 4)
        qc.mcx([6,5,3], 1)
        qc.mcx([6,5,3], 0)
        qc.x(6)
        
        qc.x(0)
        qc.ccx(0,1,6)
        qc.x(0)
        
        qc.x(6)
        qc.mcx([6,5,1], 4)
        qc.mcx([6,5,1], 3)
        qc.mcx([6,5,1], 2)
        qc.x(6)
        
        qc.x(4)
        qc.ccx(6,4,3)
        qc.ccx(6,4,0)
        qc.x(4)
        
        qc.ccx(0,1,6)
        
        qc.x(0)
        qc.x(1)
        qc.ccx(0,1,5)
        qc.ccx(0,1,6)
        qc.x(0)
        qc.x(1)
        
        qc.x(6)
        qc.mcx([6,4,3,2], 5)
        qc.mcx([6,4,3,2], 1)
        qc.mcx([6,4,3,2], 0)
        qc.x(6)
        
        qc.x(5)
        qc.mcx([6,5,0], 1)
        qc.mcx([6,5,0], 4)
        qc.x(5)
        
        qc.x(4)
        qc.x(5)
        qc.mcx([2,3,4,5], 6)
        qc.mcx([2,3,4,5], 0)
        qc.x(4)
        qc.x(5)
        
        qc.x(0)
        qc.x(1)
        qc.mcx([0,1,5], 6)
        qc.mcx([0,1,5], 4)
        qc.x(0)
        qc.x(1)
        
        qc.x(2)
        for i in range(4):
            qc.mcx([0,1,2], i+3)
        qc.x(2)
        
        for j in range(4):
            qc.x(j+3)
        qc.mcx([6,5,4,1], 0)
        qc.mcx([6,5,4,1], 2)
        qc.x(0)
        qc.x(2)
        for k in range(3):
            qc.x(k+4)
        qc.mcx([0,1,2,3], 6)
        qc.x(3)
        qc.x(2)
        qc.x(0)
        
        qc.x(7)
        for l in range(3):
            qc.x(l+3)
        qc.mcx([6,5,1], 2)
        qc.x([6,5,2])
        qc.x(5)
        qc.mcx([7,6,5,4,3,2], 0)
        qc.mcx([7,6,5,4,3,2], 1)
        for m in range(6):
            qc.x(m+2)
        
        qc.x([0,1,2])
        qc.mcx([0,1,2], 6)
        qc.x([0,1,2])
        
        qc.x([6,4,3,2])
        qc.mcx([6,5,4,3,2], 0)
        qc.x([6,4,3,2])
        qc.x(3)
        qc.mcx([0,1,2,3],6)
        qc.x(3)
        
        qc.x(5)
        qc.mcx([5,4,3,1,0], 2)
        qc.mcx([5,4,2,1,0], 3)
        qc.mcx([5,4,3,1,0], 2)
        qc.x(5)
        
        qc.x([1,2,3])
        qc.mcx([0,1,2,3], 7)
        qc.mcx([0,1,2,3], 6)
        qc.x([1,2,3])
        
        qc.cx(7,4)
        qc.cx(7,2)
        qc.cx(7,1)
        
        qc.ccx(7,6,5)
        qc.ccx(7,6,2)
        
        qc.x(4)
        qc.mcx([4,5,6], 7)
        qc.x(4)
        
        qc.ccx(7,6,5)
        for n in range(3):
            qc.ccx(7,6,n+2)
        
        qc.x([3,5])
        qc.mcx([3,4,5,6], 7)
        qc.x([3,5])
        
        qc.x([3,5,6])
        qc.mcx([3,4,5,6], 7)
        qc.x([3,5,6])
        
        qc.x(0)
        qc.ccx(0,7,1)
        qc.ccx(0,7,2)
        qc.ccx(0,7,4)
        qc.x(0)
        
        for a in range(5):
            qc.x(a+2)
        qc.mcx([6,5,4,3,2], 0)
        qc.mcx([6,5,4,3,2], 7)
        for b in range(5):
            qc.x(b+2)
    qc=qc.to_gate()
    qc.name=f"{5}^{power}mod(143)"
    c_U=qc.control()
    return c_U

n=8
qc=QuantumCircuit(2*n,n)

#Defining QFT
qft=QFT(n, do_swaps=True, inverse=True, name='$QFT^†$')

#Distributing over the states
for i in range(n):
    qc.h(i)
qc.x(n)
qc.barrier()

#Deploying Modulo Exponent
for q in range(n):
    qc.append(U(n, 2**q),
          [q]+[i+n for i in range(n)])
    
#Deploying IQFT
qc.barrier()
qc.append(qft,range(n))

#Visualize
qc.draw(output='mpl')

#Measure the Ckt.
qc.measure(range(n), range(n))
fig1=qc.draw(output='mpl')
fig1.savefig('Circuit for N=143')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
fig2=plot_histogram(counts)
fig2.savefig('Output Spectrum for N=143')
print(time)

df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Counts'])
#rint(df_counts)
pd.set_option('display.max_rows', None)
print(df_counts)

#Using Contd. Fraction
phi=(115,256)
coeffi=list(ct.continued_fraction(phi))
convergents=list(ct.convergents(phi))
print("cont frac of phi:",coeffi)
print("Convergents:",convergents)

#Determining the prime factors
import math as mt
a=5;
N1=(a**10)+1
N2=(a**10)-1
prime1=mt.gcd(N1, 143)
prime2=mt.gcd(N2, 143)
print(f"Prime factors for 33 is {prime1},{prime2}")
print("Job Done!")

#Information
qc.count_ops()
