from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
def peres_gate(a,b,c):
    global circ_peres_gate
    qr1 = QuantumRegister(3)
    circ_peres_gate = QuantumCircuit(qr1) #创建电路
    circ_peres_gate.h(a)
    circ_peres_gate.t(b)
    circ_peres_gate.t(c)
    circ_peres_gate.cx(a,b)
    circ_peres_gate.tdg(b)
    circ_peres_gate.cx(c,a)
    circ_peres_gate.tdg(a)
    circ_peres_gate.cx(c,b)
    circ_peres_gate.cx(c,a)
    circ_peres_gate.t(b)
    circ_peres_gate.t(c)
    circ_peres_gate.cx(a,b)
    circ_peres_gate.h(a)
    circ_peres_gate.tdg(b)
    circ_peres_gate.name = 'peres_gate'

peres_gate(0,1,2)

qr = QuantumRegister(3)
qc = ClassicalRegister(3)
circuit = QuantumCircuit(qr,qc)

circuit.x(qr[2])
circuit.append(circ_peres_gate.to_instruction(),[qr[0],qr[1],qr[2]])

for i in range(3):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()