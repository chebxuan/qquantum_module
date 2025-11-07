import qiskit.providers.ibmq.job
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute, ClassicalRegister
import matplotlib.pyplot as plt
from DLT_function import DLT_module
from PIL import Image
import numpy as np
from qiskit import IBMQ
import time

start_time = time.time()
# If you want to execute your code on a quantum chip:
My_token = 'c567b07c654b9cbf667bb4f12ae349addf2fe80fb2bd66661809f8d5fd1d25bcf3be6309834bc658b6bae05dbcd21e940cc00aa8d4939bf7e23d5a40fdde61e1' # Paste your token here
# Authenticate an account and add for use during this session. Replace string argument with your private token.
IBMQ.enable_account(My_token)
# To store your credentials locally you can run:
# IBMQ.save_account(My_token,overwrite=True)

def add_zeros(y, k):
    str_y = ''
    flag = k - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y
    return y

def max_find(arr,threshold_a,threshold_b):
    max_arr = threshold_a
    for i in range(len(arr)):
        if  max_arr < max(arr[i]) and max(arr[i]) < threshold_b:
            max_arr = max(arr[i])
    return max_arr

def min_find(arr,threshold_a,threshold_b):
    min_arr = threshold_b
    for i in range(len(arr)):
        if threshold_a < min(arr[i]) and min(arr[i]) < min_arr:
            min_arr = min(arr[i])
    return min_arr

def append_x(threshold_str,start):            #在qr【start】位置，根据threshold_a_str字符中的'1',开始添加非门
    for i in range(len(threshold_str)):
        a = threshold_str[i].find('1')
        if a >= 0:
            circuit.x(qr[start + i])

def append_ccx(threshold_str,name,ctrl):            #在qr【start】位置，根据threshold_a_str字符中的'1',开始添加非门
    circ_X = QuantumCircuit(len(threshold_str))
    for i in range(len(threshold_str)):
        a = threshold_str[i].find('1')
        if a >= 0:
            circ_X.x(i)
    circ_X.name = name
    circ_X = circ_X.to_gate().control(2,ctrl_state=ctrl)
    return circ_X

#一共有4个参数，m=8 （像素位数），k = 2 （灰度变换系数），a 线性变换最低阈值，b 线性变换最高阈值
m = 8
k = 2  # k代表的是灰度变换系数, 局限性：只能取整数

x, y = DLT_module.GNEQR(m, "C:/Users/Windows/Desktop/grayscale.bmp")  # GNEQR编码，参数(bmo图片地址)，返回(x轴量子比特数，y轴量子比特数),8位
arr = Image.open("C:/Users/Windows/Desktop/grayscale.bmp")
arr = np.array(arr)

k_str = str(bin(k))
k_str = k_str.replace('0b', '')
k_qbit = len(k_str)

threshold_a = 30                                                #线性变换最低阈值 a（人为设定）
threshold_a_str = str(bin(threshold_a)).replace('0b', '')
threshold_a_str = add_zeros(threshold_a_str, m)

threshold_b = 230                                               #线性变换最高阈值 b（人为设定）
threshold_b_str = str(bin(threshold_b)).replace('0b', '')
threshold_b_str = add_zeros(threshold_b_str, m)

qr = QuantumRegister(x + y + 3 * m + 2 * k_qbit, name='qreg')
qc = ClassicalRegister(x + y + m)
circuit = QuantumCircuit(qr, qc)

COM = DLT_module.Quantum_COM(m)
MSUB = DLT_module.Quantum_MSUB(m)
MUL = DLT_module.Quantum_MUL(k_qbit, m)
MADD = DLT_module.Quantum_MADD(m)

ar_GNEQR = []
ar_COM1 = []
ar_COM2 = []
ar_MSUB = []
ar_MUL = []
ar_MADD = []

#GNEQR
for i in range(2 * k_qbit + m, 2 * (k_qbit + m), 1):
    ar_GNEQR.append(qr[i])

for i in range(2 * k_qbit + 3 * m, 2 * k_qbit + 3 * m + x + y, 1):
    ar_GNEQR.append(qr[i])  # GNEQR添加输入(ar1)

circuit.append(DLT_module.circ_GNEQR.to_instruction(), ar_GNEQR)

#COM1
circuit.barrier()
ar_COM1.append(qr[0])
for i in range(m):  # 先添加像素，在添加最低像素值，交叉
    ar_COM1.append(qr[2 * k_qbit + m + i])
    ar_COM1.append(qr[2 * k_qbit + 2 * m + i])

append_x(threshold_a_str, 2 * k_qbit + 2 * m)                        #线性变换最低阈值a，加入COM1判断辅助比特
circuit.append(COM, ar_COM1)
append_x(threshold_a_str, 2 * k_qbit + 2 * m)                        #辅助比特变为|0>


#COM2
circuit.barrier()
ar_COM2.append(qr[1])
for i in range(m):  # 先添加像素，在添加最低像素值，交叉
    ar_COM2.append(qr[2 * k_qbit + m + i])
    ar_COM2.append(qr[2 * k_qbit + 2 * m + i])

append_x(threshold_b_str, 2 * k_qbit + 2 * m)                       #线性变换最低阈值b，加入COM2判断辅助比特
circuit.append(COM, ar_COM2)
append_x(threshold_b_str, 2 * k_qbit + 2 * m)                        #辅助比特变为|0>

#MSUB
circuit.barrier()
for i in range(m):  # 先添加像素，在添加最低像素值，交叉
    ar_MSUB.append(qr[2 * k_qbit + m + i])
    ar_MSUB.append(qr[2 * k_qbit + 2 * m + i])

circ_a = append_ccx(threshold_a_str, 'a','10')
circ_b = append_ccx(threshold_b_str, 'b','11')

arr_a_b = []
arr_a_b.append(qr[0])
arr_a_b.append(qr[1])
for i in range(m):
    arr_a_b.append(qr[2*k_qbit + 2*m+i])

circuit.append(circ_a,arr_a_b)                       #线性变换最低阈值b，加入C2MSUB辅助比特
circuit.append(circ_b,arr_a_b)                       #线性变换最低阈值a，加入C2MSUB辅助比特
circuit.append(MSUB, ar_MSUB)
circuit.append(circ_b,arr_a_b)                        #辅助比特变为|0>
circuit.append(circ_a,arr_a_b)

#MUL
circuit.barrier()
ar_MUL.append(qr[20])
ar_MUL.append(qr[21])
for i in range(2 * k_qbit + 2 * m-2):
    ar_MUL.append(qr[2+i])

circuit.x(qr[21])
circuit.ccx(qr[0],qr[1],qr[20],ctrl_state='10')                      #contral k= 1 or 2
circuit.ccx(qr[0],qr[1],qr[21],ctrl_state='10')
circuit.append(MUL, ar_MUL)
circuit.ccx(qr[0],qr[1],qr[21],ctrl_state='10')
circuit.ccx(qr[0],qr[1],qr[20],ctrl_state='10')                      #辅助比特变为|0>
circuit.x(qr[21])

#MADD
circuit.barrier()
for i in range(m):  # 先添加像素，在添加最低像素值，交叉
    ar_MADD.append(qr[2*k_qbit + 2*m + i])
    ar_MADD.append(qr[2*k_qbit + i])

circuit.append(circ_a,arr_a_b)      #辅助比特,线性变换最低阈值a
circuit.append(circ_b,arr_a_b)      #辅助比特,线性变换最低阈值b
circuit.append(MADD, ar_MADD)

'''circuit.barrier()
for i in range(m):
    circuit.measure(qr[2 * k_qbit + 2 * m + i],qc[i])#测试全部

for i in range(x+y):
    circuit.measure(qr[2 * k_qbit + 3 * m+i],qc[m+i])'''

'''my_provider = IBMQ.get_provider()
backend  = my_provider.get_backend('ibmq_qasm_simulator')
# backend = Aer.get_backend('qasm_simulator')  # 本地实现
job = execute(circuit, backend, shots=20000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()    #输出字典形式，统计某个结果出现次数
DLT_module.GNEQR_decode(m,x,y,dict_result)            #GNEQR解码，参数(x轴量子比特数，y轴量子比特数，字典输出)'''
circuit.draw(output='mpl',scale=0.5,fold=160,initial_state = True)
plt.show()
'''DLT_module.draw("test_part2")  #保存图像

over_time = time.time()
total_time = over_time - start_time
print(time.strftime("The program ran for %H ：%M ：%S ",time.gmtime(total_time)))         #程序运行时间'''
# print('深度 = ', circuit.depth())