from qiskit import QuantumRegister, QuantumCircuit, Aer, execute, ClassicalRegister
import matplotlib.pyplot as plt
from qiskit.circuit.library import MCXGate,HGate,XGate,CRXGate,PauliGate
from qiskit.quantum_info import Clifford,random_clifford
from qiskit.quantum_info.operators import Operator,Pauli,pauli          #Operator包含矩阵的运算已经封装成门的方法
from DLT_function import DLT_module
from PIL import Image
import numpy as np

def append_ccx(threshold_str,name,ctrl):            #在qr【start】位置，根据threshold_a_str字符中的'1',开始添加非门
    circ_X = QuantumCircuit(len(threshold_str))
    for i in range(len(threshold_str)):
        a = threshold_str[i].find('1')
        if a >= 0:
            circ_X.x(i)
    circ_X.name = name
    circ_X = circ_X.to_gate().control(2,ctrl_state=ctrl)
    return circ_X

qr = QuantumRegister(10, name='qreg')
qc = ClassicalRegister(4,name='creg')
circuit = QuantumCircuit(qr, qc)

'''受控门电路填入控制位的方法'''
gate = MCXGate(2).control(3,ctrl_state='000')           #MCXGate()括号内能填入控制位

'''经典寄存器用作控制位的方法'''
gate.c_if(qc[0],1)                                      #经典寄存器可以作为控制位

'''一般门制成受控门的方法'''
qr1 = QuantumCircuit(2)
cliff = random_clifford(2)
qr1.append(cliff,[0,1])
qr1.name = 'cliff'
c_clifford = qr1.to_gate().control(1,ctrl_state='0')            #一般门制成受控门的方法

for i in range(5):
    circuit.x(qr[i])

'''多受控多非门的方法'''
arr = []
for i in range(5):
    arr.append(qr[5+i])
cca = append_ccx('110','a','10')
circuit.append(cca,arr)

'''线路解构方法'''
print(circuit.decompose().draw())

'''线路置零方法'''
circuit.reset(qr[0])                                                #线路置零

circuit.append(gate, [0, 1, 2, 3, 4, 5])
# circuit.append(cliff,[0,1])
circuit.append(c_clifford,[0,1,2])


'''给出门的矩阵形式'''
Hgate = HGate().control(1,ctrl_state='0')
print("Hgate = ",Hgate.to_matrix())                            #给出带受控位的H门矩阵形式（解构）
print(Hgate.power(1/2).to_matrix())

Xgate = XGate()
print("Xgate = ",Xgate.to_matrix())
print(Xgate.control(1,ctrl_state='0').power(1/2).to_matrix())    #注意CX的Sqrt形式的矩阵形式

print(CRXGate(90).to_matrix())


'''将矩阵形式封装成门的方法'''
circuit.barrier()
circuit.reset(qr[0])                                                #线路置零
#Pauli-XX
xgate = Operator([[0,1],[1,0]])
circuit.append(xgate,[qr[0]])
circuit.append(XGate(),[qr[0]])
# circuit.append(Xgate(),[qr[9]])
'''from qiskit import QuantumRegister, QuantumCircuit, Aer, execute, ClassicalRegister
import matplotlib.pyplot as plt
from qiskit.circuit.library import MCXGate,HGate,XGate,CRXGate,PauliGate
from qiskit.quantum_info import Clifford,random_clifford
from qiskit.quantum_info.operators import Operator,Pauli,pauli
from DLT_function import DLT_module
from PIL import Image
import numpy as np

qr = QuantumRegister(10, name='qreg')
qc = ClassicalRegister(2,name='creg')
# 将矩阵封装成门电路的方法
circuit = QuantumCircuit(qr, qc)
xgate = Operator([[0,1],[1,0]])
circuit.measure(qr[0],qc[0])

circuit.append(xgate,[qr[0]])
circuit.measure(qr[0],qc[0])

circuit.append(XGate(),[qr[0]])
# circuit.append(Xgate(),[qr[9]])


backend = Aer.get_backend('qasm_simulator')    #本地实现
job = execute(circuit, backend,shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()
print(dict_result)

circuit.draw(output='mpl',scale=0.5,fold=160,initial_state = True)      #mpl代表渲染模式，scale代表规模，fold代表显示宽度，initialstate代表线路初始状态显示（全零）
plt.show()'''

'''绘图方法'''
circuit.draw(output='mpl',scale=0.5,fold=160,initial_state = True)      #mpl代表渲染模式，scale代表规模，fold代表显示宽度，initialstate代表线路初始状态显示（全零）
plt.show()





