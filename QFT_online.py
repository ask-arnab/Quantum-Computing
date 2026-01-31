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

def swap(n):
    qc=QuantumCircuit(n)
#Swapping
    if(n%2==0):
        N=n//2
        for i in range(N):
            k=n-1-i;
            qc.swap(i,k)
    else:
        N=(n-1)//2
        for i in range(N):
            k=n-1-i
            qc.swap(i,k)
            qc.name="SWAP"
    return(qc) 

def phase(n):
    qc=QuantumCircuit(n)
#Phase inclusion
    for i in range (0,n,1):
        for j in range(i):
            phase=-2*np.pi/(2**(np.abs(i-j+1)))
            qc.cp(phase,j,i)
        qc.h(i)
        qc.name="Phase"
    return(qc)
#Input
def io(n):
    qc=QuantumCircuit(n)
    qc.x(0)
    qc.x(n-1)
    qc.name="Input"
    return(qc)
#inv.phase
def inv_phase(n):
    cir=phase(n).inverse()
    cir.name="Inv. Phase"
    return(cir)
#inv. swap
def inv_swap(n):
    cir=swap(n).inverse()
    cir.name="Inv. SWAP"
    return(cir)

n=int(input("Enter the no. of qubits"))
qc=QuantumCircuit(n)
qc.append(io(n),range(n))
qc.append(swap(n),range(n))
qc.append(phase(n),range(n))
qc.append(inv_phase(n),range(n))
qc.append(inv_swap(n),range(n))
qc.draw(output='mpl')
#measure
qc.measure_all()
#Simulate the ckt.
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
print(counts)
plot_histogram(counts)
