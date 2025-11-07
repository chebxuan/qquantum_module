from function import module
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute, ClassicalRegister
import matplotlib.pyplot as plt
from DLT_function import DLT_module
from PIL import Image
import numpy as np


def add_zeros(y, k):
    str_y = ''
    flag = k - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y
    return y


def max_find(arr):
    max_arr = max(arr[0])
    for i in range(len(arr)):
        if max(arr[i]) > max_arr:
            max_arr = max(arr[i])
    return max_arr


def min_find(arr):
    min_arr = min(arr[0])
    for i in range(len(arr)):
        if min(arr[i]) < min_arr:
            min_arr = min(arr[i])
    return min_arr


m = 8
k = 2  # k代表的是灰度变换系数, 局限性：只能取整数
arrafter_min = 100          #变换后最低，像素起始

x, y = DLT_module.GNEQR(m, "C:/Users/Windows/Desktop/test(2x2).bmp")  # GNEQR编码，参数(bmo图片地址)，返回(x轴量子比特数，y轴量子比特数),8位
arr = Image.open("C:/Users/Windows/Desktop/test(2x2).bmp")
arr = np.array(arr)

k_str = str(bin(k))
k_str = k_str.replace('0b', '')
k_bit = len(k_str)

arr_min = min_find(arr)
arr_max = max_find(arr)
arr_min_str = str(bin(arr_min)).replace('0b', '')
arr_min_str = add_zeros(arr_min_str, m)


arrafter_max = arrafter_min +  k * (arr_max - arr_min)
arrafter_min_str = str(bin(arrafter_min)).replace('0b', '')
arrafter_min_str = add_zeros(arrafter_min_str, m + k_bit)

qr = QuantumRegister(x + y + 3 * m + 2 * k_bit)
qc = ClassicalRegister(x + y + m)
circuit = QuantumCircuit(qr, qc)

module.MSUB(m)
module.MUL(k_bit, m)
module.MADD(k_bit + m)

ar_GNEQR = []
ar_MSUB = []
ar_MUL = []
ar_MADD = []

#GNEQR
for i in range(2 * k_bit + m, 2 * (k_bit + m), 1):
    ar_GNEQR.append(qr[i])

for i in range(2 * k_bit + 3 * m, 2 * k_bit + 3 * m + x + y, 1):
    ar_GNEQR.append(qr[i])  # GNEQR添加输入(ar1)

circuit.append(DLT_module.circ_GNEQR.to_instruction(), ar_GNEQR)

#MSUB
circuit.barrier()
for i in range(len(arr_min_str)):
    a = arr_min_str[i].find('1')
    if a >= 0:
        circuit.x(qr[2 * k_bit + 2 * m + i])

for i in range(m):  # 先添加像素，在添加最低像素值，交叉
    ar_MSUB.append(qr[2 * k_bit + m + i])
    ar_MSUB.append(qr[2 * k_bit + 2 * m + i])

circuit.append(module.circ_MSUB.to_instruction(), ar_MSUB)

for i in range(len(arr_min_str)):
    a = arr_min_str[i].find('1')
    if a >= 0:
        circuit.x(qr[2 * k_bit + 2 * m + i])

#MUL
circuit.barrier()
for i in range(2 * k_bit + 2 * m):
    ar_MUL.append(qr[i])
for i in range(len(k_str)):
    a = k_str[i].find('1')
    if a >= 0:
        circuit.x(qr[i])

circuit.append(module.circ_MUL.to_instruction(), ar_MUL)

for i in range(len(k_str)):
    a = k_str[i].find('1')
    if a >= 0:
        circuit.x(qr[i])

#MADD
circuit.barrier()
for i in range(len(arrafter_min_str)):
    a = arrafter_min_str[i].find('1')
    if a >= 0:
        circuit.x(qr[k_bit + 2*m + i])

for i in range(k_bit + m):  # 先添加像素，在添加最低像素值，交叉
    if i < k_bit:
        ar_MADD.append(qr[i])
    else:
        ar_MADD.append(qr[k_bit + 2*m + i])
    ar_MADD.append(qr[k_bit + i])

circuit.append(module.circ_MADD.to_instruction(), ar_MADD)


circuit.barrier()
'''
for i in range(m):
    circuit.measure(qr[2 * k_bit + 2 * m + i],qc[i])#测试全部

for i in range(x+y):
    circuit.measure(qr[2 * k_bit + 3 * m+i],qc[m+i])'''

# backend = Aer.get_backend('qasm_simulator')  # 本地实现
# job = execute(circuit, backend, shots=100000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
# dict_result = job.result().get_counts()     #输出字典形式，统计某个结果出现次数
# DLT_module.GNEQR_decode(m,x,y,dict_result)            #GNEQR解码，参数(x轴量子比特数，y轴量子比特数，字典输出)
circuit.draw(output='mpl')
plt.show()
# DLT_module.draw("OUTPUT")  #保存图像
