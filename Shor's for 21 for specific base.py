#Shor's Algorithm for N=21; base =4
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
#making the Quantum Circuit

#Creating target register
T=QuantumRegister(3,name='c')

#Creating work register
W=QuantumRegister(2,name='q')

#Creating Classical Register
cl=ClassicalRegister(3)

#Making Quantum Circuit
qc=QuantumCircuit(T,W,cl)

#Visualizing
qc.draw(output='mpl')

#for |c0,c1,c2> and |q0,q1> the right most qubit is the least significant bit

#Distributing among the states.
for i in range(3):
    qc.h(i)
qc.barrier()

#Visualization
qc.draw(output='mpl')

#Appling U1
qc.cx(2,4)
qc.barrier()
qc.draw(output='mpl')

#Appling U2
qc.cx(1,4)
qc.cx(4,3)
qc.ccx(1,3,4)
qc.cx(4,3)
qc.barrier()
qc.draw(output='mpl')

#Appling U4
qc.x(4)
qc.ccx(0,4,3)
qc.x(4)
qc.cx(4,3)
qc.ccx(0,3,4)
qc.cx(4,3)
qc.barrier()
qc.draw(output='mpl')

#Appling IQFT
qft=QFT(3,do_swaps=True,inverse=True)
qc.append(qft,range(3))
qc.barrier()
qc.draw(output='mpl')   

#Measuring the qubits
qc.measure(range(3), range(3))
qc.draw(output='mpl')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
plot_histogram(counts)

#Printing the counts in tabular form
df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Counts'])
print(df_counts)

#Continued Fraction Method
phi=(8,32)
coeffi=list(ct.continued_fraction(phi))
convergents=list(ct.convergents(phi))
print("cont frac of phi:",coeffi)
print("Convergents:",convergents)

#Check for primes
a=4
#for a=2 the primes are trivial.
N1=(a**1.5)+1
N2=(a**1.5)-1
prime1=gcd(N1, 21)
prime2=gcd(N2, 21)
print(f"Prime factors for 21 is {prime1},{prime2}")
print("Job Done!")