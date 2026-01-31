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

#Define Modulo Exponenet
def U(n,power):
    qc=QuantumCircuit(n)
    for iteration in range(power):
        for i in range(7):
            qc.swap(0,i+1)
            
        qc.cx(0,3)
        
        qc.x(1)
        qc.mcx([0,1,6], 4)
        qc.x(1)
        
        qc.x(1)
        qc.mcx([0,1,2], 4)
        qc.x(1)
        
        qc.x(1)
        qc.mcx([0,1,2,5], 4)
        qc.x(1)
        
        qc.x(3)
        for j in reversed(range(3)):
            qc.mcx([0,1,2,3], j+4)
        qc.x(3)
        qc.x(3)
        for k in reversed(range(2)):
            qc.mcx([0,1,2,3,4], k+5)
        qc.x(3)
        
        qc.x([1,6])
        qc.mcx([0,1,6,7], 5)
        qc.mcx([0,1,6,7], 4)
        qc.x([1,6])
        
        qc.x([1,2,3,4])
        qc.mcx([0,1,2,3,4,7], 6)
        qc.x([1,2,3,4])
        
        qc.x([0,1,2])
        qc.mcx([0,1,2,3,7], 4)
        qc.mcx([0,1,2,3,7], 5)
        qc.mcx([0,1,2,3,7], 6)
        qc.x([0,1,2])
        
        qc.x([1,2,4,6])
        qc.mcx([7,6,4,3,2,1], 0)
        qc.x([1,2,4,6])
        
        qc.x([1,2,6])
        qc.mcx([0,1,2,6,7], 3)
        qc.x([1,2,6])
        
        qc.x([1,2,3,4,5,6])
        qc.mcx([0,1,2,3,4,5,6], 7)
        qc.x([1,2,3,4,5,6])
    qc=qc.to_gate()
    qc.name=f"{2}^{power}mod(247)"
    c_U=qc.control()
    return c_U

n=9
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
fig1.savefig('Circuit for N=247')


#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
fig2=plot_histogram(counts)
fig2.savefig('Output Spectrum for N=247')
print(time)

#Printing as column
df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Counts'])
#rint(df_counts)
pd.set_option('display.max_rows', None)
print(df_counts)

#Using Contd. Fraction
phi=(270,512)
coeffi=list(ct.continued_fraction(phi))
convergents=list(ct.convergents(phi))
print("cont frac of phi:",coeffi)
print("Convergents:",convergents)

#Determining the prime factors
import math as mt
a=2;
N1=(a**18)+1
N2=(a**18)-1
prime1=mt.gcd(N1, 247)
prime2=mt.gcd(N2, 247)
print(f"Prime factors for 33 is {prime1},{prime2}")
print("Job Done!")

#Information
qc.depth()
qc.count_ops()
