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
from qiskit.circuit.library import QFT, MCMT
import qiskit.circuit.library as qulib
simulator = Aer.get_backend('aer_simulator')
simstate = Aer.get_backend('statevector_simulator')

# Defining Modulo Exponent


def U(n, power):
    qc = QuantumCircuit(n)
    for iteration in range(power):
        qc.swap(0, 1)
        qc.swap(0, 2)
        qc.swap(0, 3)
        qc.swap(0, 4)
        qc.swap(0, 5)
        qc.swap(0, 6)
        
        qc.cx(0,3)
        qc.cx(0,5)
        
        qc.ccx(0,2,6)
        
        #mcswap=qulib.SwapGate().control(2)
        #qc.append(mcswap,[0,1,5,6])
        qc.ccx(0,1,4)
        qc.ccx(0,1,5)
        qc.ccx(0,1,6)
        
        #qc.ccx(1,2,4)
        #qc.ccx(1,2,5)
        mcswap=qulib.SwapGate().control(2)
        qc.append(mcswap,[1,2,4,5])
        
        mcswap=qulib.SwapGate().control(2)
        qc.append(mcswap,[5,6,3,0])
        qc.x(3)
        qc.mcx([0,3,2], 5)
        qc.mcx([0,3,2], 6)
        qc.x(3)
        
        mcswap=qulib.SwapGate().control(2)
        qc.append(mcswap,[5,6,4,0])
        qc.ccx(5,6,3)
        qc.ccx(5,6,4)
        qc.mcx([0,3,4], 5)
        qc.mcx([0,3,4], 6)
        
        mcswap=qulib.SwapGate().control(2)
        qc.append(mcswap,[5,6,4,0])
        qc.x(1)
        qc.mcx([0,1,2,3,5], 6)
        qc.x(6)
        qc.mcx([0,1,2,3,6], 5)
        qc.x(1)
        qc.x(6)
        
        mcswap=qulib.SwapGate().control(2)
        qc.append(mcswap,[5,6,3,4])
        qc.ccx(6,5,0)
        qc.x(3)
        qc.mcx([0,3,4], 5)
        qc.mcx([0,3,4], 6)
        qc.mcx([0,3,5], 4)
        qc.x(3)
        
        mcswap=qulib.SwapGate().control(2)
        qc.append(mcswap,[5,6,4,0])
        qc.ccx(5,6,3)
        qc.x(2)
        qc.mcx([0,1,2,3], 5)
        qc.mcx([0,1,2,3], 6)
        qc.x(2)
        
        qc.x([0,3])
        mcswap=qulib.SwapGate().control(4)
        qc.append(mcswap,[0,1,2,3,4,5])
        qc.x([0,3])
        
        qc.mcx([6,4,3], 0)
        qc.x([1,2])
        qc.mcx([0,1,2,6], 4)
        qc.mcx([0,1,2,6], 3)
        qc.x([3,4])
        qc.mcx([0,1,2,3,4], 6)
        qc.x([1,2,3,4])
    qc = qc.to_gate()
    qc.name = f"{2}^{power}mod(87)"
    c_U = qc.control()
    return c_U


# Creating Quantum Ckt.
n = 7
# ncounts=(2*n)+1

# Defining IQFT
qft = QFT(n, do_swaps=True, inverse=True, name='$QFT^†$')
qft1=qft.decompose()
qc = QuantumCircuit(2*n, n)
# Distributing between the States
for i in range(n):
    qc.h(i)
qc.x(n)


# Deploying Modulo Exponent
for q in range(n):
    qc.append(U(n, 2**q),
              [q]+[i+n for i in range(n)])

# Deploying IQFT

qc.append(qft1, range(n))
qc1=qc.decompose()

# Visualize
qc.draw(output='mpl')

# Measure the Ckt.
qc.measure(range(n), range(n))
qc.draw(output='mpl')
#fig1.savefig('Circuit for N=123')

# Simulate the Ckt.
simulator = Aer.get_backend('aer_simulator')
tqc = transpile(qc1, simulator)
counts = simulator.run(tqc).result().get_counts()
time = simulator.run(tqc).result().time_taken
plot_histogram(counts)
#fig2.savefig('Output Spectrum for N=123')
print(time)

# Printing as column
df_counts = pd.DataFrame.from_dict(counts, orient='index', columns=['Counts'])
# rint(df_counts)
pd.set_option('display.max_rows', None)
print(df_counts)

# Using Contd. Fraction
phi = (19,128)
coeffi = list(ct.continued_fraction(phi))
convergents = list(ct.convergents(phi))
print("cont frac of phi:", coeffi)
print("Convergents:", convergents)

# Determining the prime factors
a = 2
N1 = a**(10)+1
N2 = a**(10)-1
prime1 = mt.gcd(int(N1), 123)
prime2 = mt.gcd(int(N2), 123)
print(f"Prime factors for 123 is {prime1},{prime2}")
print("Job Done!")

# Information
qc1.count_ops()
qc1.depth()
#
df = pd.DataFrame.from_dict(counts, orient='index')
df.head()
df[1] = df.index.copy()
df.head()
df.columns = ['Counts', 'Bits(b)']
df.head(2)
df['Bits(S)'] = df.iloc[:, 1].astype(str)
df.head(2)
#df.drop([2], axis=1, inplace=True)
df['Bits(D)'] = df.iloc[:, 1].apply(lambda x: int(x, 2))
df.dtypes
df.head(2)
#df.drop(['Bits(D'], axis=1, inplace=True)
df.head(2)
df.iloc[:,3].shape
for i in range(92):
    y = (df.iloc[i, 3])
    i1=(y,128)
    coeffi = list(ct.continued_fraction(i1))
    convergents = list(ct.convergents(i1))
    #print("cont frac of phi:", coeffi)
   # print("Bit=",df.iloc[i,3], convergents)
    print(f"Bits={y}\n convergents={convergents}")
