from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
def toffoli_gate(a,b,c):
    global circ_toffoli_gate
    qr1 = QuantumRegister(3)
    circ_toffoli_gate = QuantumCircuit(qr1) #创建电路
    circ_toffoli_gate.h(a)
    circ_toffoli_gate.t(a)
    circ_toffoli_gate.t(b)
    circ_toffoli_gate.t(c)
    circ_toffoli_gate.cx(b,c)
    circ_toffoli_gate.cx(a,b)
    circ_toffoli_gate.cx(c,a)
    circ_toffoli_gate.tdg(b)
    circ_toffoli_gate.cx(c,b)
    circ_toffoli_gate.tdg(a)
    circ_toffoli_gate.tdg(b)
    circ_toffoli_gate.tdg(c)
    circ_toffoli_gate.cx(a,b)
    circ_toffoli_gate.cx(c,a)
    circ_toffoli_gate.h(a)
    circ_toffoli_gate.cx(b,c)
    circ_toffoli_gate.name = 'toffoli_gate'

toffoli_gate(0,1,2)

qr = QuantumRegister(3)
qc = ClassicalRegister(3)
circuit = QuantumCircuit(qr,qc)

circuit.x(qr[1])
circuit.x(qr[2])
circuit.append(circ_toffoli_gate.to_instruction(),[qr[0],qr[1],qr[2]])

for i in range(3):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()