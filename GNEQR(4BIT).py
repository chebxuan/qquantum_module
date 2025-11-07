import numpy as np
from PIL import Image
import math
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
from qiskit.circuit.library import MCXGate
from qiskit.tools.visualization import plot_histogram, plot_state_city
import matplotlib.pyplot as plt
from function import module
from DLT_function import DLT_module

def add_zeros(y,k):
    str_y = ''
    flag = k - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y
    return y

arr = Image.open("C:/Users/Windows/Desktop/yan(4bit).bmp")        #目前都还是处理二值图像
arr = np.array(arr)
print(arr)

# m = 4
# pixel_x =len(arr)                   #图片的x长度
# pixel_y =len(arr[0])                #图片的y长度
#
# x=int(math.log2(pixel_x))           #x轴设置量子比特个数
# y=int(math.log2(pixel_y))           #y轴设置量子比特个数
#
# # print(arr)
# # print(pixel_x,pixel_y,x,y)
#
#
# qr = QuantumRegister(x+y+m)
# qc = ClassicalRegister(x+y+m)
# circuit = QuantumCircuit(qr, qc)
#
# qr_all = []
# for i in range(x+y):
#     qr_all.append(qr[i+m])
#
# for i in range(x+y):
#     circuit.h(qr[i+m])
#
# for i in range(pixel_x):
#     x_str = str(bin(i))
#     x_str = x_str.replace('0b', '')
#     x_str = add_zeros(x_str,x)
#     for j in range(pixel_y):
#         y_str = str(bin(j))
#         y_str = y_str.replace('0b', '')
#         y_str = add_zeros(y_str, y)
#
#         m_str = str(bin(arr[i][j]))
#         m_str = m_str.replace('0b', '')
#         m_str = add_zeros(m_str,m)
#
#         com_xy = x_str + y_str
#         com = m_str + com_xy
#         # print(com_xy)
#         gate = MCXGate(x + y, ctrl_state=com_xy[::-1])      #为了使字符串按 x(高->低) + y(高->低) 的顺序赋予控制位
#         if arr[i][j]>0:
#             for q in range(len(m_str)):           #必须是像素值大于0才添加
#                 a = com[q].find('1')                #定位字符串中的1，位置是q
#                 if a >= 0:
#                     qr_all.append(qr[q])
#                     circuit.append(gate,qr_all)
#                     qr_all.pop()
#
# '''到这里已经完成图片的GNEQR编码，插入后续的量子线路处理，实现'''
# circuit.barrier()
# for i in range(x+y+m):
#     circuit.measure(qr[i], qc[i])  #根据线路输出端顺序的不同，需要注意测量的排布，目前是 像素+x轴+y轴排布
# # circuit.draw(output='mpl')
# # plt.show()
# print("线路搭建完成")
#
# '''到这里开始输出结果的GNEQR解码'''
# backend = Aer.get_backend('qasm_simulator')  # 本地实现
# job = execute(circuit, backend, shots=10000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
# dict_result = job.result().get_counts()     #输出字典形式，统计某个结果出现次数
# list_result = list(dict_result.items())
# Aux_arr = []
#
# for i in range(len(arr)):
#     Aux_arr.append([])      #Aux_arr存储输出结果
#
# for i in range(len(arr)):
#     for j in range(len(arr[i])):
#         Aux_arr[i].append('')           #辅助数组，存储输出结果图像编码
# print(list_result)
# flag = 0
# for i in range(pixel_x):
#     for j in range(pixel_y):
#         a = list_result[flag][0][::-1]
#         flag = flag + 1
#         int_x = eval('0b' + a[m:x+m])
#         int_y = eval('0b' + a[x+m:x+y+m])                         #这段的主要作用是根据坐标排布图片编码数组的顺序，方便直接调用draw
#         a = a[0:m]+','+a[m:x+m]+','+a[x+m:x+y+m]                #切片，因为draw输入数据的格式类似于[0,000,000]
#         Aux_arr[int_x][int_y]=Aux_arr[int_x][int_y]+a
#
# np.save('figure.npy',Aux_arr)   #保存图像编码数据
# DLT_module.draw("OUTPUT")  #保存图像
