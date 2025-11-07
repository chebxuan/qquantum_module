import numpy as np
from PIL import Image
from function import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
def add_zeros(y,k):
    str_y = ''
    flag = k - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y
    return y

arr = Image.open("C:/Users/Windows/Desktop/Figure24(a).bmp")
arr = np.array(arr)
print(arr)
x_str=''
y_str=''

m = 1
n = 8
k = 4
a = 3
bin_a = '0011'  #若要改动a变量，这里要修改
module.COM(k)
module.IADD(k)
Aux_arr = []
for i in range(len(arr)):
    Aux_arr.append([])
for i in range(len(arr)):
    x_str = str(bin(i))
    x_str = x_str.replace('0b', '')
    x_str = add_zeros(x_str,k)
    for j in range(len(arr[i])):
        ar = []
        qr = QuantumRegister(2*m+2*k+1)
        qc = ClassicalRegister(m+2*k)
        circuit = QuantumCircuit(qr, qc)
        y_str = str(bin(j))
        y_str = y_str.replace('0b', '')
        y_str = add_zeros(y_str,k)
        com = module.joint(y_str,bin_a,k)
        if arr[i][j] == 1:
            circuit.x(qr[m])
        circuit.x(qr[2*m])
        for q in range(len(com)):
            count = 0
            a = com[q].find('1')
            if a>=0 :
                circuit.x(qr[q+1+2*m])

        for q in range(2*k+1):
            ar.append(qr[q+2*m])

        circuit.append(module.circ_COM.to_instruction(), ar)

        for q in range(m):
            circuit.ccx(qr[2*m],qr[m+q],qr[q])

        circuit.append(module.circ_IADD.to_instruction(), ar)

        circuit.x(qr[2 * m])

        for q in range(m):
            circuit.measure(qr[q], qc[q])

        for q in range(2*k):
            circuit.measure(qr[2*m+1+q],qc[m+q])

        backend = Aer.get_backend('qasm_simulator')  # 本地实现
        job = execute(circuit, backend, shots=1)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
        dict_result = job.result().get_counts()
        list_result = list(dict_result.items())
        # print(list_result[0][0])
        # print(list_result[0][0][m+2*k-1])
        # circuit.draw(output='mpl')
        # plt.show()
        Aux_arr[i].append(list_result[0][0][m+2*k-1] + ',' + x_str + ',' + module.cross_reverse(k,list_result[0][0])) #k代表位数5，取出交叉字符串

np.save('figure.npy',Aux_arr)
module.draw("Figure24(c)")