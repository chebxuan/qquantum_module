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

def joint_22(y, a,k):               #图21的交叉
    com = ''
    str_y = ''
    flag = k - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y

    com = com + y[0]
    com = com + y[1]
    for i in range(len(a)):
        com = com + y[i + 2]
        com = com + a[i]

    return com

arr = Image.open("C:/Users/Windows/Desktop/Figure22(a).bmp")
arr = np.array(arr)
print(arr)
x_str=''
y_str=''

m = 1
n = 10
k = 5
a = 7
bin_a = '111'  #若要改动a变量，这里要修改
module.MADD(k-2)
module.CMADD(k-2)
Aux_arr = []
for i in range(len(arr)):
    Aux_arr.append([])      #Aux_arr存储输出结果
for i in range(len(arr)):
    x_str = str(bin(i))
    x_str = x_str.replace('0b', '')
    x_str = add_zeros(x_str,k)
    for j in range(len(arr[i])):
        ar1 = []
        ar2 = []
        qr = QuantumRegister(2*k-2)
        qc = ClassicalRegister(k)
        circuit = QuantumCircuit(qr, qc)
        y_str = str(bin(j))
        y_str = y_str.replace('0b', '')

        com = joint_22(y_str,bin_a,k)
        for q in range(len(com)):
            count = 0
            a = com[q].find('1')
            if a>=0 :
                circuit.x(qr[q])

        for q in range(2,2*k-2,1):
            ar1.append(qr[q])

        ar2.append(qr[0])
        for q in range(2,2*k-2,1):
            ar2.append(qr[q])

        circuit.append(module.circ_MADD.to_instruction(), ar1)
        circuit.append(module.circ_CMADD.to_instruction(), ar2)
        circuit.measure(qr[0],qc[0])
        circuit.measure(qr[1], qc[1])
        for q in range(k-2):
            circuit.measure(qr[2*q+2], qc[q+2])

        backend = Aer.get_backend('qasm_simulator')  # 本地实现
        job = execute(circuit, backend, shots=1)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
        dict_result = job.result().get_counts()     #输出字典形式，统计某个结果出现次数
        list_result = list(dict_result.items())
        # circuit.draw(output='mpl')
        # plt.show()
        Aux_arr[i].append(str(arr[i][j]) + ',' + x_str + ',' + list_result[0][0][::-1]) #k代表位数5，取出交叉字符串
    #构造量子线路
# print(Aux_arr)
np.save('figure.npy',Aux_arr)   #保存图像编码数据
module.draw("Figure22(d)")  #保存图像