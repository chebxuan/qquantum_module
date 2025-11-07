from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
def CA(a,b,c,d):
    global circ_CA
    qr1 = QuantumRegister(4)
    circ_CA = QuantumCircuit(qr1) #创建电路
    circ_CA.cx(d,b)
    circ_CA.cx(b,a)
    circ_CA.h(d)
    circ_CA.tdg(a)
    circ_CA.cx(d,b)
    circ_CA.cx(d,a)
    circ_CA.t(a)
    circ_CA.t(b)
    circ_CA.cx(d,b)
    circ_CA.cx(b,a)
    circ_CA.tdg(a)
    circ_CA.tdg(b)
    circ_CA.tdg(d)
    circ_CA.cx(d,a)
    circ_CA.h(b)
    circ_CA.cx(c,b)
    circ_CA.h(d)
    circ_CA.cx(b,d)
    circ_CA.t(b)
    circ_CA.tdg(c)
    circ_CA.tdg(d)
    circ_CA.cx(c,d)
    circ_CA.cx(c,b)
    circ_CA.t(d)
    circ_CA.cx(b,d)
    circ_CA.cx(d,c)
    circ_CA.tdg(b)
    circ_CA.t(c)
    circ_CA.tdg(d)
    circ_CA.h(b)
    circ_CA.h(d)
    circ_CA.cx(d,a)
    circ_CA.t(a)
    circ_CA.t(b)
    circ_CA.t(d)
    circ_CA.cx(b,a)
    circ_CA.cx(d,b)
    circ_CA.tdg(a)
    circ_CA.tdg(b)
    circ_CA.cx(d,a)
    circ_CA.t(a)
    circ_CA.cx(d,b)
    circ_CA.cx(b,a)
    circ_CA.h(d)
    circ_CA.cx(d,b)
    circ_CA.name = 'CA'

CA(0,1,2,3)
qr = QuantumRegister(4)
qc = ClassicalRegister(4)
circuit = QuantumCircuit(qr,qc)

# circuit.x(qr[0])
# circuit.x(qr[2])
# circuit.x(qr[3])
circuit.append(circ_CA.to_instruction(),[qr[0],qr[1],qr[2],qr[3]])

for i in range(4):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()