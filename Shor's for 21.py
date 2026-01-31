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

#Implementation in qiskit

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
simulator=Aer.get_backend('aer_simulator')
simstate=Aer.get_backend('statevector_simulator')

#Creating controlled f(x) gate

def controlled_amod15(a,power):
    U=QuantumCircuit(4)
    for iteration in range(power):
        if a in [2,13]:
            U.swap(2,3)
            U.swap(1,2)
            U.swap(0,1)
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

ncounts=8;
a=7;

#Creating QFT

def qft(n):
    qc=QuantumCircuit(n)
    #swapping
    r=int((n)/2)
    for k in range(0,r,1):
        j=(n-1)-k;
        qc.swap(k,j)
    #Involving Quantum Phase
    if n==0:
        return qc
    n-=1
    for N in range (n,0,-1):
        qc.h(N)
        for qubit in range(N):
            qc.cp((-np.pi)/2**(N-qubit),qubit,N)
    qc.name="QFT"
    return qc

#Making Quantum Circuit
qc=QuantumCircuit(ncounts+4,ncounts)
for q in range(ncounts):
    qc.h(q)
qc.x(ncounts)

#implementing controlled U
for q in range(ncounts):
    qc.append(controlled_amod15(a, 2**q),
          [q]+[i+ncounts for i in range(4)])

#implementing inverse QFT
qc.append(qft(ncounts),range(ncounts))
qc.measure(range(8), range(8))
qc.draw(output='mpl')

#Simulating the ckt. through aer simulator
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
print(counts)
plot_histogram(counts)

import pandas as pd
import fractions as fr

rows,Phase=[],[]
for i in counts:
    decimal_counts=int(i,2)
    phase=decimal_counts/(2**ncounts)
    Phase.append(phase)
    frac=fr.Fraction(phase).limit_denominator(15)
    rows.append([f"{i}(bin) = {decimal_counts:>3}(dec)",
                 f"{decimal_counts}/{2**ncounts} = {phase:.2f}",
                 f"{frac.numerator}/{frac.denominator}"])
                 
#Print the phases
heads=["output","phase","Phase Fraction"]
df=pd.DataFrame(rows,columns=heads)
print (df)

#Prime factor calculations
#we've seen high peaks have their denominator is 4; so r=4
N1=(a**2)+1
N2=(a**2)-1
prime1=gcd(N1, 15)
prime2=gcd(N2, 15)
print(f"Prime factors for 15 is {prime1},{prime2}")