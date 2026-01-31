#Shor's Algorithm for N=15 and for any base.
#Test by Classical Algorithm
N=int(input("Enter the number"));
x=int(input("Choose Base"));
r=1;
count=0;
while True:
    R=(x**r)%(N);
    count=count+1;
    print(f"{R}mod({N})\n")
    if (R==1):
        break;
    else:
        r=r+1;
print(f"period={count}\n r={r}")
#two numbers
n1=(x**(r/2)+1);
n2=(x**(r/2)-1);
import math;
def gcd(x,y):
    while y:
        x, y = y, x % y
    return x
print("prime factors are\n")
print(gcd(n1,N))
print(gcd(n2,N))
#Quantum Part of Shor's Algo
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
#Creating the Moduler Exponent.
def controlled_amod15(a,power):
    U=QuantumCircuit(4)
    for iteration in range(power):
        if a in [2,13]:
            U.swap(0,1)
            U.swap(1,2)
            U.swap(2,3)
        if a in [7,8]:
            U.swap(0,1)
            U.swap(1,2)
            U.swap(2,3)
        if a in [4, 11]:
            U.swap(1,3)
            U.swap(0,2)
        if a in [7,11,13]:
            for q in range(4):
                U.x(q)
    U=U.to_gate()
    U.name=f"{a}^{power}mod(15)"
    c_U=U.control()
    return c_U
##no. of qubits for work register=log_2(15)~4
n=4
##no. of qubits for target register
ncounts=(2*n+1)
##Choosing base
a=2
#Creating QFT
qft=QFT(ncounts,do_swaps=True,inverse=True)
#Creating the Quantum Ckt.
w=QuantumRegister(n)
t=QuantumRegister(ncounts)
cl=ClassicalRegister(ncounts)
qc=QuantumCircuit(w,t,cl)
#Distributing all the states
for q in range(ncounts):
    qc.h(q)
qc.x(ncounts)
#Appling Controlled U
qc.barrier()
for q in range(ncounts):
    qc.append(controlled_amod15(a, 2**q),
          [q]+[i+ncounts for i in range(4)])
#Appling IQFT
qc.barrier()
qc.append(qft,range(ncounts))
#Visualizing the Ckt.
qc.draw(output='mpl')
#Measuring the Ckt.
qc.barrier()
qc.measure(range(ncounts), range(ncounts))
#Visualizing after Measurement
qc.draw(output='mpl')
qc.count_ops()
#Simulate the Ckt. through Aer Simulator
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
plot_histogram(counts)
#Printing the counts as tabular form
df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Counts'])
print(df_counts)
#Using Continued Fraction for determining the phase
phi=(128,512)
coeffi=list(ct.continued_fraction(phi))
convergents=list(ct.convergents(phi))
print("cont frac of phi:",coeffi)
print("Convergents:",convergents)
#Determining the Prime Factors
a=2;
N1=(a**2)+1
N2=(a**2)-1
prime1=gcd(N1, 15)
prime2=gcd(N2, 15)
print(f"Prime factors for 15 is {prime1},{prime2}")
print("Job Done!")