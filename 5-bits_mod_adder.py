import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
from  qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
module.pg1_optimal(0,1,2)
module.tr2_optimal(0,1,2)

qr = QuantumRegister(10)
qc = ClassicalRegister(10)
circuit = QuantumCircuit(qr,qc)

# for i in range(10):
#     circuit.x(qr[i])

circuit.cx(qr[1],qr[0])
circuit.cx(qr[3],qr[2])
circuit.cx(qr[5],qr[4])
circuit.cx(qr[7],qr[6])
circuit.cx(qr[3],qr[0])
circuit.cx(qr[5],qr[3])
circuit.cx(qr[7],qr[5])

circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[7],qr[8],qr[9]])
circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[5],qr[6],qr[7]])
circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[3],qr[4],qr[5]])
circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[0],qr[2],qr[3]])

circuit.append(module.circ_tr2_optimal.to_instruction(),[qr[3],qr[4],qr[5]])
circuit.append(module.circ_tr2_optimal.to_instruction(),[qr[5],qr[6],qr[7]])
circuit.append(module.circ_tr2_optimal.to_instruction(),[qr[7],qr[8],qr[9]])

circuit.cx(qr[4],qr[5])
circuit.cx(qr[6],qr[7])
circuit.cx(qr[8],qr[9])
circuit.cx(qr[7],qr[5])
circuit.cx(qr[5],qr[3])
circuit.cx(qr[3],qr[2])
circuit.cx(qr[5],qr[4])
circuit.cx(qr[7],qr[6])

for i in range(10):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。

dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()
