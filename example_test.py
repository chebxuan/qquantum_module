import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
module.another_toffoli_gate(0,1,2)
module.fredkin_gate(0,1,2)
module.peres_gate(0,1,2)
module.tr1_optimal(0,1,2)
module.tr2_optimal(0,1,2)
module.toffoli_gate(0,1,2)
module.pg3_optimal(0,1,2)
module.pg2_optimal(0,1,2)
module.pg1_optimal(0,1,2)
module.CA(0,1,2,3)

qr = QuantumRegister(3)
qc = ClassicalRegister(3)
circuit = QuantumCircuit(qr,qc)

# circuit.x(qr[0])
# circuit.x(qr[1])
# circuit.x(qr[2])

# circuit.append(module.circ_another_toffoli_gate.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_fredkin_gate.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_peres_gate.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_tr1_optimal.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_tr2_optimal.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_toffoli_gate.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_pg3_optimal.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_pg2_optimal.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_pg1_optimal.to_instruction(),[qr[0],qr[1],qr[2]])
# circuit.append(module.circ_CA.to_instruction(),[qr[0],qr[1],qr[2],qr[3]])

for i in range(3):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()

