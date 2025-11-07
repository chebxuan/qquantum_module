import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
from  qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
module.pg1_optimal(0,1,2)
module.tr2_optimal(0,1,2)

qr = QuantumRegister(11)
qc = ClassicalRegister(11)
circuit = QuantumCircuit(qr,qc)

# for i in range(10):
#     circuit.x(qr[i+1])

circuit.cx(qr[2],qr[1])
circuit.cx(qr[4],qr[3])
circuit.cx(qr[6],qr[5])
circuit.cx(qr[8],qr[7])
circuit.cx(qr[2],qr[0])
circuit.cx(qr[4],qr[2])
circuit.cx(qr[6],qr[4])
circuit.cx(qr[8],qr[6])

circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[8],qr[9],qr[10]])
circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[6],qr[7],qr[8]])
circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[4],qr[5],qr[6]])
circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[2],qr[3],qr[4]])
circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[0],qr[1],qr[2]])

circuit.append(module.circ_tr2_optimal.to_instruction(),[qr[2],qr[3],qr[4]])
circuit.append(module.circ_tr2_optimal.to_instruction(),[qr[4],qr[5],qr[6]])
circuit.append(module.circ_tr2_optimal.to_instruction(),[qr[6],qr[7],qr[8]])
circuit.append(module.circ_tr2_optimal.to_instruction(),[qr[8],qr[9],qr[10]])

circuit.cx(qr[3],qr[4])
circuit.cx(qr[5],qr[6])
circuit.cx(qr[7],qr[8])
circuit.cx(qr[9],qr[10])

circuit.cx(qr[8],qr[6])
circuit.cx(qr[6],qr[4])
circuit.cx(qr[4],qr[2])
circuit.cx(qr[2],qr[1])
circuit.cx(qr[4],qr[3])
circuit.cx(qr[6],qr[5])
circuit.cx(qr[8],qr[7])

for i in range(11):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。

dict_result = job.result().get_counts()
print(dict_result)

# plot_histogram(dict_result)                 #直方图

circuit.draw(output='mpl')
plt.show()