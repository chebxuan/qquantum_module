import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
module.tr1_optimal(0,1,2)
module.pg3_optimal(0,1,2)
module.pg1_optimal(0,1,2)

n = int(input("(n>=3)输入n="))

qr = QuantumRegister(2*n+1)
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)

for i in range(0,2*n+1):
    circuit.x(qr[i])

for i in range(4,2*n-1,2):
    circuit.cx(qr[i],qr[i-1])

for i in range(4,2*n-1,2):
    circuit.cx(qr[i],qr[i-2])

for i in range(2*n,3,-2):
    circuit.append(module.circ_tr1_optimal.to_instruction(),[qr[i-2],qr[i-1],qr[i]])

circuit.append(module.circ_pg3_optimal.to_instruction(),[qr[0],qr[1],qr[2]])

for i in range(2,2*n-1,2):
    circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[i],qr[i+1],qr[i+2]])
    circuit.ccx(qr[0], qr[i+2], qr[i+1])

for i in range(2*n-2,3,-2):
    circuit.cx(qr[i],qr[i-2])

circuit.cx(qr[0],qr[2])

for i in range(4,2*n-1,2):
    circuit.cx(qr[i],qr[i-1])

for i in range(2*n+1):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()