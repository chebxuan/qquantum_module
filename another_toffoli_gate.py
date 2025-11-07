from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
def another_toffoli_gate(a,b,c):
    global circ_another_toffoli_gate
    qr1 = QuantumRegister(3)
    circ_another_toffoli_gate = QuantumCircuit(qr1) #创建电路
    circ_another_toffoli_gate.h(b)
    circ_another_toffoli_gate.t(a)
    circ_another_toffoli_gate.t(b)
    circ_another_toffoli_gate.t(c)
    circ_another_toffoli_gate.cx(a,c)
    circ_another_toffoli_gate.cx(b,a)
    circ_another_toffoli_gate.tdg(a)
    circ_another_toffoli_gate.cx(c,b)
    circ_another_toffoli_gate.cx(c,a)
    circ_another_toffoli_gate.tdg(a)
    circ_another_toffoli_gate.tdg(b)
    circ_another_toffoli_gate.tdg(c)
    circ_another_toffoli_gate.cx(b,a)
    circ_another_toffoli_gate.cx(c,b)
    circ_another_toffoli_gate.cx(a,c)
    circ_another_toffoli_gate.h(b)
    circ_another_toffoli_gate.name = 'another_toffoli_gate'

another_toffoli_gate(0,1,2)

qr = QuantumRegister(3)
qc = ClassicalRegister(3)
circuit = QuantumCircuit(qr,qc)

circuit.x(qr[0])
circuit.x(qr[2])
circuit.append(circ_another_toffoli_gate.to_instruction(),[qr[0],qr[1],qr[2]])

for i in range(3):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()
