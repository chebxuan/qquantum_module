import numpy as np
from PIL import Image
from function import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
def add_zeros(y):
    str_y = ''
    flag = 5 - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y
    return y
# 需要修改补零个数
arr = Image.open("C:/Users/Windows/Desktop/Figure20(a).bmp")
arr = np.array(arr)
print(arr)
x_str=''
y_str=''

m = 1
n = 10
k = 5
a = 7
bin_a = '00111'  #若要改动a变量，这里要修改
module.CMSUB(k)
Aux_arr = []
for i in range(len(arr)):
    Aux_arr.append([])
for i in range(len(arr)):
    x_str = str(bin(i))
    x_str = x_str.replace('0b', '')
    x_str = add_zeros(x_str)
    for j in range(len(arr[i])):
        ar = []
        qr = QuantumRegister(2*k+1)
        qc = ClassicalRegister(2*k)
        circuit = QuantumCircuit(qr, qc)
        y_str = str(bin(j))
        y_str = y_str.replace('0b', '')
        com = module.joint(y_str,bin_a,k)

        circuit.x(qr[0])    #简化后，第一位是受控位
        for q in range(len(com)):
            count = 0
            a = com[q].find('1')
            if a>=0 :
                circuit.x(qr[q+1])

        for q in range(2*k+1):
            ar.append(qr[q])

        circuit.append(module.circ_CMSUB.to_instruction(), ar)

        for q in range(1,2*k+1,1):
            circuit.measure(qr[q], qc[q-1])

        backend = Aer.get_backend('qasm_simulator')  # 本地实现
        job = execute(circuit, backend, shots=1)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
        dict_result = job.result().get_counts()
        list_result = list(dict_result.items())
        # print(list_result[0][0])
        # circuit.draw(output='mpl')
        # plt.show()
        Aux_arr[i].append(str(arr[i][j]) + ',' + x_str + ',' + module.cross_reverse(k,list_result[0][0])) #k代表位数5，取出交叉字符串

np.save('figure.npy',Aux_arr)
module.draw("Figure20(c)")