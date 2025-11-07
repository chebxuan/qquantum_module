import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt

'''#测试M

a=[]
n = int(input("输入n="))
module.M(n)         #长度是11

qr = QuantumRegister(2*n+1,'qreg')
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)

for i in range(2*n+1):
    a.append(qr[i])

for i in range(n):
    circuit.x(n+1+i)
circuit.append(module.circ_M.to_instruction(),a)

for i in range(2*n+1):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()

'''

'''
#测试CADD

a=[]
n = int(input("输入n="))
module.CADD(n)

qr = QuantumRegister(2*n+2)
qc = ClassicalRegister(n+1)
circuit = QuantumCircuit(qr,qc)

circuit.x(qr[0])
for i in range(2,2*n+2,1):
    circuit.x(qr[i])

for i in range(2 * n + 2):
    a.append(qr[i])

circuit.append(module.circ_CADD.to_instruction(),a)

circuit.measure(qr[1],qc[0])
for i in range(n):
    circuit.measure(qr[2*i+2], qc[i+1])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()
'''

'''#测试CMADD

a=[]
n = int(input("输入n="))
module.CMADD(n)

qr = QuantumRegister(2*n+1)
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)


for i in range(1,2 * n + 1):
    circuit.x(qr[i])

for i in range(2 * n + 1):
    a.append(qr[i])

circuit.append(module.circ_CMADD.to_instruction(),a)

for i in range(2*n+1):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()

'''

'''#CMSUB

a=[]
n = int(input("输入n="))
module.CMSUB(n)

qr = QuantumRegister(2*n+1)
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)


for i in range(0,2 * n + 1):
    circuit.x(qr[i])

for i in range(2 * n + 1):
    a.append(qr[i])

circuit.append(module.circ_CMSUB.to_instruction(),a)

for i in range(2*n+1):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()

'''
'''
#ADD

a=[]
n = int(input("输入n="))
module.ADD(n)

qr = QuantumRegister(2*n+1)
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)


for i in range(1,2 * n + 1):
    circuit.x(qr[i])

for i in range(2 * n + 1):
    a.append(qr[i])

circuit.append(module.circ_ADD.to_instruction(),a)

for i in range(2*n+1):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()'''


'''#IADD
a=[]
n = int(input("输入n="))
module.IADD(n)

qr = QuantumRegister(2*n+1)
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)


for i in range(1,2 * n + 1):
    circuit.x(qr[i])

for i in range(2 * n + 1):
    a.append(qr[i])

circuit.append(module.circ_IADD.to_instruction(),a)

for i in range(2*n+1):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()'''


'''#COM
a=[]
n = int(input("输入n="))
module.COM(n)

qr = QuantumRegister(2*n+1)
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)


for i in range(1,2 * n + 1):
    circuit.x(qr[i])

for i in range(2 * n + 1):
    a.append(qr[i])

circuit.append(module.circ_COM.to_instruction(),a)

for i in range(2*n+1):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()
'''

'''
#CAR
a=[]
n = int(input("输入n="))
module.CAR(n)

qr = QuantumRegister(2*n+1)
qc = ClassicalRegister(2*n+1)
circuit = QuantumCircuit(qr,qc)


for i in range(1,2 * n + 1):
    circuit.x(qr[i])

for i in range(2 * n + 1):
    a.append(qr[i])

circuit.append(module.circ_CAR.to_instruction(),a)

for i in range(2*n+1):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()
'''


'''#MADD
a=[]
n = int(input("输入n="))
module.MADD(n)

qr = QuantumRegister(2*n)
qc = ClassicalRegister(2*n)
circuit = QuantumCircuit(qr,qc)


for i in range(2 * n):
    circuit.x(qr[i])

for i in range(2 * n):
    a.append(qr[i])

circuit.append(module.circ_MADD.to_instruction(),a)

for i in range(2*n):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()
'''


'''#MSUB
a=[]
n = int(input("输入n="))
module.MSUB(n)

qr = QuantumRegister(2*n)
qc = ClassicalRegister(2*n)
circuit = QuantumCircuit(qr,qc)


for i in range(2 * n):
    circuit.x(qr[i])

for i in range(2 * n):
    a.append(qr[i])

circuit.append(module.circ_MSUB.to_instruction(),a)

for i in range(2*n):
    circuit.measure(qr[i], qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()

'''


'''#MUL
a=[]
m = 3
n = 2
module.MUL(m,n)

qr = QuantumRegister(2*(n+m)+2)
qc = ClassicalRegister(n+m)
circuit = QuantumCircuit(qr,qc)


for i in range(m):
    circuit.x(qr[i])

for i in range(n):
    circuit.x(qr[2*m+n+i])

for i in range(2*(n+m)):
    a.append(qr[i])

circuit.append(module.circ_MUL.to_instruction(),a)

for i in range(n+m):
    circuit.measure(qr[m+i],qc[i])

backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl')
plt.show()'''

