from qiskit import QuantumRegister, QuantumCircuit, Aer, execute, ClassicalRegister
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
xgate = Operator([[(1/(2**0.5))*1,(1/(2**0.5))*(0+1.0j)],[(1/(2**0.5))*1,(1/(2**0.5))*(0-1.0j)]])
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
plt.show()
#
# from time import strftime
# from time import gmtime
#
# print(strftime("%H:%M:%S", gmtime(2000)))
