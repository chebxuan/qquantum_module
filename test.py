import numpy as np
from PIL import Image
import math
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
from qiskit.circuit.library import MCXGate
from qiskit.tools.visualization import plot_histogram, plot_state_city
import matplotlib.pyplot as plt
from function import module
import module_gate

def add_zeros(y,k):
    str_y = ''
    flag = k - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y
    return y

arr = Image.open("C:/Users/Windows/Desktop/123.bmp").convert("RGB")       #目前都还是处理二值图像
arr = np.array(arr,dtype=np.uint8)
# print("原始数据",arr)

# print(arr[0])           # the first row of figure
# print(arr[0][0])        # the first row and the first column of figure
# print(arr[0][0][0])     # R of the pixel
# print(arr[0][0][1])     # G of the pixel
# print(arr[0][0][2])     # B of the pixel

pixel_x =len(arr)                   #图片的x长度
pixel_y =len(arr[0])                #图片的y长度

x=int(math.log2(pixel_x))           #x轴设置量子比特个数
y=int(math.log2(pixel_y))           #y轴设置量子比特个数

qr = QuantumRegister(x+y+6)
qc = ClassicalRegister(x+y+6)
circuit = QuantumCircuit(qr, qc)
# print(x,y)

qr_all = []
for i in range(x+y):
    qr_all.append(qr[i+6])

for i in range(x+y+3):
    circuit.h(qr[i+3])

# circuit.draw(output='mpl')
# plt.show()

m = 8                   # m represent the depth of color
qr_all = []
for i in range(x+y+3):              #because of len(L) == 3
    qr_all.append(qr[i+3])

for i in range(pixel_x):
    x_str = str(bin(i))
    x_str = x_str.replace('0b', '')
    x_str = add_zeros(x_str,x)
    for j in range(pixel_y):
        y_str = str(bin(j))
        y_str = y_str.replace('0b', '')
        y_str = add_zeros(y_str, y)
        R_str = add_zeros(str(bin(arr[i][j][0])).replace('0b', ''), m)
        G_str = add_zeros(str(bin(arr[i][j][1])).replace('0b', ''), m)
        B_str = add_zeros(str(bin(arr[i][j][2])).replace('0b', ''), m)
        # print(R_str,G_str,B_str)
        for k in range(m-1,-1,-1):
            if R_str[k] + G_str[k] + B_str[k] == '000':
                continue
            else:
                # print(R_str[k] + G_str[k] + B_s
                RGB_str = R_str[k] + G_str[k] + B_str[k]
                com_LXY = add_zeros(str(bin(m-k-1)).replace('0b', ''), 3) + x_str +y_str
                com = RGB_str + com_LXY

                gate = MCXGate(len(com_LXY), ctrl_state=com_LXY[::-1])  # 为了使字符串按 x(高->低) + y(高->低) 的顺序赋予控制位
                for q in range(len(RGB_str)):  # 必须是像素值大于0才添加
                    a = RGB_str[q].find('1')  # 定位字符串中的1，位置是q
                    if a >= 0:
                        qr_all.append(qr[q])
                        circuit.append(gate, qr_all)
                        qr_all.pop()
'''到这里已经完成图片的QRCI编码，插入后续的量子线路处理，实现'''
circuit.barrier()
for i in range(x+y+6):
    circuit.measure(qr[i], qc[i])  #根据线路输出端顺序的不同，需要注意测量的排布，目前是 像素+x轴+y轴排布

print("线路搭建完成")

'''到这里开始输出结果的GNEQR解码'''
backend = Aer.get_backend('qasm_simulator')  # 本地实现
job = execute(circuit, backend, shots=10000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()     #输出字典形式，统计某个结果出现次数
list_result = list(dict_result.items())
# print(list_result)

Aux_result = []
Aux_result_sort = []
Aux_arr = []
# print(pixel_x,pixel_y)
for i in range(pixel_x):
    Aux_result.append([])
    Aux_result_sort.append([])
    Aux_arr.append([])
    for j in range(pixel_y):
        Aux_result[i].append([])
        Aux_result_sort[i].append([])
        Aux_arr[i].append([])

for i in range(pixel_x):
    for j in range(pixel_y):
        # print(add_zeros(str(bin(j)).replace('0b', ''), y)[::-1],add_zeros(str(bin(i)).replace('0b', ''), x)[::-1])
        order_y = add_zeros(str(bin(j)).replace('0b', ''), y)[::-1]
        order_x = add_zeros(str(bin(i)).replace('0b', ''), x)[::-1]
        for flag in range(len(list_result)):
            if list_result[flag][0][0:y] == order_y and list_result[flag][0][y:x+y] == order_x:
                Aux_result[i][j].append(list_result[flag][0][::-1])
        for flag in range(len(Aux_result[i][j])):
            for k in range(len(Aux_result[i][j])):
                # print( Aux_result[i][j][k])
                # print(eval('0b' + Aux_result[i][j][k][3:6]))
                if eval('0b' + Aux_result[i][j][k][3:6]) == flag:
                    Aux_result_sort[i][j].append(Aux_result[i][j][k])                           #if find the matching index, append it
                    break
        # print('later', Aux_result[i][j])                                                  #the first [] represent x,the second [] represent y
        # print('output', Aux_result_sort[i][j])

# print(Aux_result_sort)                                    #排序后的输出结果（按像素位置）

for i in range(pixel_x):
    for j in range(pixel_y):
        R_str = ''
        G_str = ''
        B_str = ''
        for flag in range(len(Aux_result_sort[i][j])-1,-1,-1):
            R_str = R_str + Aux_result_sort[i][j][flag][0]
            G_str = G_str + Aux_result_sort[i][j][flag][1]
            B_str = B_str + Aux_result_sort[i][j][flag][2]
        # print("当i,j = ", i ,j)
        # print(R_str,G_str,B_str)
        R_str = eval('0b' + R_str)
        G_str = eval('0b' + G_str)
        B_str = eval('0b' + B_str)
        # print(R_str,G_str,B_str)
        Aux_arr[i][j].append(R_str)
        Aux_arr[i][j].append(G_str)
        Aux_arr[i][j].append(B_str)

# print(Aux_arr)

Aux_arr = np.array(Aux_arr)  # 将数组类型转化为np.array，以符合numpy图片读取格式
print(Aux_arr)
'''从这里开始改，frommarray之后数据有误'''
image = Image.fromarray(Aux_arr,'RGB')  # 构建图像格式
image.show()
image.save("C:/Users/Windows/Desktop/" + "TEST" + ".bmp")  # 图片存储以及命名
# circuit.draw(output='mpl')
# plt.show()
