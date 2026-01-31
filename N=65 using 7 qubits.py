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

#Defining Modulo Exponent
def U(n,power):
    qc=QuantumCircuit(n)
    for iteration in range(power):
        qc.cx(0,1)
        
        qc.x([1,2])
        qc.mcx([0,1,2], 3)
        qc.x([1,2])
        
        qc.x(2)
        qc.mcx([0,1,2,3],4)
        qc.x(2)
        
        qc.x([1,2,3])
        qc.mcx([4,3,2,1],0)
        qc.x([1,2,3])
        
        qc.x([1,2,3])
        qc.mcx([0,1,2,3,4], 5)
        qc.x([1,2,3])
        qc.x([1,2,3])
        qc.mcx([1,2,3,4,5], 0)
        qc.x([1,2,3])
        
        qc.x([2,3])
        mcswap=qulib.SwapGate().control(3)
        qc.append(mcswap,[4,3,2,0,1])
        qc.x([2,3])
        qc.x(0)
        qc.ccx(0,1,2)
        qc.ccx(0,1,3)
        qc.ccx(0,1,4)
        #mct=MCMT('x',2,3)
        #qc.append(mct,range(5))
        qc.x(0)
        
        qc.x([0,2])
        mcswap=qulib.SwapGate().control(3)
        qc.append(mcswap,[0,1,2,3,4])
        qc.mcx([0,1,2,3], 5)
        qc.x([0,2])
        
        qc.x(0)
        mcswap=qulib.SwapGate().control(4)
        qc.append(mcswap,[5,4,2,0,1,3])
        qc.x(0)
        qc.mcx([2,3,4,5], 0)
        
        qc.mcx([1,2,4,5], 3)
        qc.x(3)
        mcswap=qulib.SwapGate().control(4)
        qc.append(mcswap,[5,4,3,2,1,0])
        qc.x(3)
        
        qc.mcx([0,1,2,3], 4)
        qc.mcx([0,1,2,3], 5)
        #mct=MCMT('x',4,2)
        #qc.append(mct,range(6))
        qc.x(5)
        mcswap=qulib.SwapGate().control(4)
        qc.append(mcswap,[0,2,3,5,1,4])
        qc.x(5)
        
        mcswap=qulib.SwapGate().control(4)
        qc.append(mcswap,[1,2,3,5,0,4])
        qc.mcx([1,2,4,5], 3)
        qc.x(3)
        qc.mcx([1,2,3,4],5)
        qc.x(3)
        
        qc.x([2,3])
        mcswap=qulib.SwapGate().control(3)
        qc.append(mcswap,[2,3,4,0,1])
        qc.x([2,3])
        qc.x([1,2,3])
        qc.mcx([0,1,2,3], 4)
        qc.x([1,2,3])
    qc=qc.to_gate()
    qc.name=f"{3}^{power}mod(65)"
    c_U=qc.control()
    return c_U

#Creating Quantum Ckt.
n=7
#ncounts=(2*n)+1

#Defining IQFT
qft=QFT(n,do_swaps=True,inverse=True,name='$QFT^†$')
qc=QuantumCircuit(2*n,n)
#Distributing between the States
for i in range(n):
    qc.h(i)
qc.x(n)


#Deploying Modulo Exponent
for q in range(n):
    qc.append(U(n, 2**q),
          [q]+[i+n for i in range(n)])

#Deploying IQFT

qc.append(qft,range(n))

#Visualize
qc.draw(output='mpl')

#Measure the Ckt.
qc.measure(range(n), range(n))
#fig1=qc.draw(output='mpl')
#fig1.savefig('Circuit for N=65')

#Simulate the Ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
time=simulator.run(tqc).result().time_taken
#fig2=plot_histogram(counts)
#fig2.savefig('Output Spectrum for N=65')
print(time)

#Printing as column
df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Counts'])
#rint(df_counts)
pd.set_option('display.max_rows', None)
print(df_counts)

#Using Contd. Fraction
phi=(53,128)
coeffi=list(ct.continued_fraction(phi))
convergents=list(ct.convergents(phi))
print("cont frac of phi:",coeffi)
print("Convergents:",convergents)

#Determining the prime factors
import math as mt
a=3;
N1=(a**6)+1
N2=(a**6)-1
prime1=mt.gcd(N1, 65)
prime2=mt.gcd(N2, 65)
print(f"Prime factors for 65 is {prime1},{prime2}")
print("Job Done!")

#Information
qc.count_ops()
