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
#Let our hidden bistring is b;
b = '110'
n=len(b)

#Creating Quantum Ckt.
qc=QuantumCircuit(2*n,n)
qc.draw(output='mpl')
for i in range(n):
    qc.h(i)
qc.draw(output='mpl')
qc.barrier()
qc.draw(output='mpl')
#coping the datas from 1st to 2nd registet
for j in range (n):
    qc.cx(j, j+3)
qc.draw(output='mpl')
qc.barrier()
#Simon Oracle
qc.cx(1,4)
qc.cx(1,5)
#oracle done
qc.barrier()
qc.draw(output='mpl')
qc.measure([3,4,5], [0,1,2])
qc.draw(output='mpl')
qc.h([0,1,2])
qc.draw(output='mpl')
qc.measure([0,1,2], [0,1,2])
qc.draw(output='mpl')
simulator=Aer.get_backend('aer_simulator')
tqc=transpile(qc,simulator)
counts=simulator.run(tqc).result().get_counts()
print(counts)
plot_histogram(counts)

#print results
import pandas as pd
rows=[]
accu=0
#without bitwise multiplication Simon's Algo can't be done.
def bdotz(b,z):
    accu=0;
    for i in range (n):
        accu+=int(b[i])*int(z[i])
    return(accu)
for z in (counts):
    #if you don't want to use pandas
   # print( '{}.{} = {} (mod 2)'.format(b, z, bdotz(b,z)) )
    rows.append([f"{z}",
                 f"{b}",
                 f"{accu%2}"])
heads=["y","b","b.y"]
df=pd.DataFrame(rows,columns=heads)
print (df)
    