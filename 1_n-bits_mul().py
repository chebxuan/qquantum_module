from qiskit import QuantumRegister,QuantumCircuit,ClassicalRegister
from qiskit_aer import Aer
import matplotlib.pyplot as plt

n = int(input("输入n="))

qr = QuantumRegister(2*n+1)
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)

for i in range(1,n+1,1):
    circuit.ccx(qr[0],qr[n+i],qr[i])

circuit.draw(output='mpl')
plt.show()
输入n=4