import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt

'''m = int(input("输入m="))
n = int(input("输入n="))'''

m=3
n=3
module.M(n)
module.CADD(n)

qr = QuantumRegister(2*(n+m))
qc = ClassicalRegister(n+m)
circuit = QuantumCircuit(qr,qc)

for i in range(m):
    circuit.x(qr[i])

for i in range(n):
    circuit.x(qr[2*m+n+i])

x = []
x.append(qr[m-1])
for i in range(2*n):
    x.append(qr[2*m+i])

x_add = []
for i in range(m-1):
    x_add.append([])

for i in range(m-1):
    x_add[i].append(qr[m-2-i])
    x_add[i].append(qr[2*m-2-i])
    for j in range(n):
        x_add[i].append(qr[2*m-1+j-i])
        x_add[i].append(qr[2 * m + n + j])

circuit.append(module.circ_M.to_instruction(),x)
for i in range(m-1):
    circuit.append(module.circ_CADD.to_instruction(),x_add[i])

for i in range(n+m):
    circuit.measure(qr[m+i],qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。

dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()