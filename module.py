import numpy as np
from PIL import Image
from qiskit import QuantumCircuit
import math
from qiskit.circuit.library import MCXGate

'''def get_data(address):
    myfile = open(address, 'r')
    data = myfile.read().replace('\n', '')
    return data
#获取文本数据(结果是字符串)'''
#获取txt文本数据的函数

def draw(name):
    a = np.load('figure.npy')
    aux_array = []

    for i in range(len(a)):
        aux_array.append([])        #创建辅助数组，以按编码顺序存储图像数据

    for i in range(len(a)):
        for j in range(len(a[i])):
            aux_array[i].append(0)

    for i in range(len(a)):
        for j in range(len(a[i])):
            coord = a[i][j].split(',')
            val = eval(coord[0])
            x_str = eval('0b' + coord[1])
            y_str = eval('0b' + coord[2])
            if val == 0:
                aux_array[x_str][y_str] = 255
            else:
                aux_array[x_str][y_str] = 0

    aux_array = np.array(aux_array)     #将数组类型转化为np.array，以符合numpy图片读取格式

    image = Image.fromarray(aux_array)      #构建图像格式
    image.show()
    image = image.convert("L")              #灰度图像
    image.save("C:/Users/Windows/Desktop/"+name+".bmp")     #图片存储以及命名
#绘图并保存

def joint(y, a, k):               #图19的交叉，即按顺序y[0],a[0],y[1],a[1],...顺序进行交叉
    com = ''
    str_y = ''
    flag = k - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y

    for i in range(len(a)):
        com = com + y[i]
        com = com + a[i]

    return com
#图19，数组交叉
def joint_21(y, a):               #图21的交叉，即按顺序y[0],y[1],a[0],y[2],a[1],...顺序进行交叉
    com = ''
    str_y = ''
    flag = 5 - len(y)
    if flag > 0:
        for i in range(flag):
            str_y = str_y + '0'
        y = str_y + y

    com = com + y[0]
    for i in range(len(a)):
        com = com + y[i + 1]
        com = com + a[i]

    return com
# 图21，数组交叉，若y= 010 a=0000,y前面补2个0后交叉拼接  暂定补零个数是5

def cross_reverse(k, list):
    list_aux = ''
    for i in range(k, 0, -1):
        list_aux = list_aux + list[2 * i - 1]
    return list_aux
# 取出交叉的字符串，并倒序 k=5,其中有5对数
#该函数可以通过修改线路，减少测量电路，并数组切片替换减少使用

'''def cross_reverse_21(k,list):
    list_aux=''
    for i in range(k-1,0,-1):
        list_aux = list_aux + list[2*i-1]
    list_aux = list_aux + list_aux[0]
    return  list_aux
 # 取出交叉的字符串，并倒序(最后+首字符) k=5,其中有4对数，一个控制位'''
# 取出交叉的字符串，并倒序(最后+首字符) k=5,其中有4对数，一个控制位
def another_toffoli_gate(a,b,c):
    global circ_another_toffoli_gate
    circ_another_toffoli_gate = QuantumCircuit(3) #创建电路
    circ_another_toffoli_gate.h(b)
    circ_another_toffoli_gate.t(a)
    circ_another_toffoli_gate.t(b)
    circ_another_toffoli_gate.t(c)
    circ_another_toffoli_gate.cx(a,c)
    circ_another_toffoli_gate.cx(b,a)
    circ_another_toffoli_gate.tdg(a)
    circ_another_toffoli_gate.cx(c,b)
    circ_another_toffoli_gate.cx(c,a)
    circ_another_toffoli_gate.tdg(a)
    circ_another_toffoli_gate.tdg(b)
    circ_another_toffoli_gate.tdg(c)
    circ_another_toffoli_gate.cx(b,a)
    circ_another_toffoli_gate.cx(c,b)
    circ_another_toffoli_gate.cx(a,c)
    circ_another_toffoli_gate.h(b)
    circ_another_toffoli_gate.name = 'another_toffoli_gate'

def fredkin_gate(a,b,c):
    global circ_fredkin_gate
    circ_fredkin_gate = QuantumCircuit(3) #创建电路
    circ_fredkin_gate.cx(a,b)
    circ_fredkin_gate.h(a)
    circ_fredkin_gate.t(a)
    circ_fredkin_gate.t(b)
    circ_fredkin_gate.t(c)
    circ_fredkin_gate.cx(b,c)
    circ_fredkin_gate.cx(a,b)
    circ_fredkin_gate.cx(c,a)
    circ_fredkin_gate.tdg(b)
    circ_fredkin_gate.cx(c,b)
    circ_fredkin_gate.tdg(a)
    circ_fredkin_gate.tdg(b)
    circ_fredkin_gate.tdg(c)
    circ_fredkin_gate.cx(a,b)
    circ_fredkin_gate.cx(c,a)
    circ_fredkin_gate.h(a)
    circ_fredkin_gate.cx(b,c)
    circ_fredkin_gate.cx(a,b)
    circ_fredkin_gate.name = 'fredkin_gate'

def peres_gate(a,b,c):
    global circ_peres_gate
    circ_peres_gate = QuantumCircuit(3) #创建电路
    circ_peres_gate.h(a)
    circ_peres_gate.t(b)
    circ_peres_gate.t(c)
    circ_peres_gate.cx(a,b)
    circ_peres_gate.tdg(b)
    circ_peres_gate.cx(c,a)
    circ_peres_gate.tdg(a)
    circ_peres_gate.cx(c,b)
    circ_peres_gate.cx(c,a)
    circ_peres_gate.t(b)
    circ_peres_gate.t(c)
    circ_peres_gate.cx(a,b)
    circ_peres_gate.h(a)
    circ_peres_gate.tdg(b)
    circ_peres_gate.name = 'peres_gate'

def pg1_optimal(a,b,c):
    global circ_pg1_optimal
    circ_pg1_optimal = QuantumCircuit(3) #创建电路
    circ_pg1_optimal.h(a)
    circ_pg1_optimal.cx(b,a)
    circ_pg1_optimal.cx(a,c)
    circ_pg1_optimal.t(a)
    circ_pg1_optimal.tdg(b)
    circ_pg1_optimal.tdg(c)
    circ_pg1_optimal.cx(b,c)
    circ_pg1_optimal.cx(b,a)
    circ_pg1_optimal.t(c)
    circ_pg1_optimal.cx(a,c)
    circ_pg1_optimal.cx(c,b)
    circ_pg1_optimal.tdg(a)
    circ_pg1_optimal.t(b)
    circ_pg1_optimal.tdg(c)
    circ_pg1_optimal.h(a)
    circ_pg1_optimal.name = 'pg1_optimal'
#pg1_optimal_测试完成
def pg2_optimal(a,b,c):
    global circ_pg2_optimal
    circ_pg2_optimal = QuantumCircuit(3) #创建电路
    circ_pg2_optimal.h(a)
    circ_pg2_optimal.tdg(a)
    circ_pg2_optimal.tdg(b)
    circ_pg2_optimal.tdg(c)
    circ_pg2_optimal.cx(b,c)
    circ_pg2_optimal.cx(c,a)
    circ_pg2_optimal.cx(a,b)
    circ_pg2_optimal.tdg(a)
    circ_pg2_optimal.t(b)
    circ_pg2_optimal.t(c)
    circ_pg2_optimal.cx(c,b)
    circ_pg2_optimal.t(b)
    circ_pg2_optimal.cx(c,a)
    circ_pg2_optimal.cx(a,b)
    circ_pg2_optimal.h(a)
    circ_pg2_optimal.name = 'pg2_optimal'
#pg2_optimal_测试完成
def pg3_optimal(a,b,c):
    global circ_pg3_optimal
    circ_pg3_optimal = QuantumCircuit(3) #创建电路
    circ_pg3_optimal.h(b)
    circ_pg3_optimal.cx(b,a)
    circ_pg3_optimal.cx(c,b)
    circ_pg3_optimal.t(a)
    circ_pg3_optimal.cx(c,a)
    circ_pg3_optimal.tdg(a)
    circ_pg3_optimal.t(b)
    circ_pg3_optimal.tdg(c)
    circ_pg3_optimal.cx(b,a)
    circ_pg3_optimal.cx(c,b)
    circ_pg3_optimal.cx(a,c)
    circ_pg3_optimal.tdg(a)
    circ_pg3_optimal.tdg(b)
    circ_pg3_optimal.t(c)
    circ_pg3_optimal.h(b)
    circ_pg3_optimal.name = 'pg3_optimal'
#pg3_optimal_测试完成
def toffoli_gate(a,b,c):
    global circ_toffoli_gate
    circ_toffoli_gate = QuantumCircuit(3) #创建电路
    circ_toffoli_gate.h(a)
    circ_toffoli_gate.t(a)
    circ_toffoli_gate.t(b)
    circ_toffoli_gate.t(c)
    circ_toffoli_gate.cx(b,c)
    circ_toffoli_gate.cx(a,b)
    circ_toffoli_gate.cx(c,a)
    circ_toffoli_gate.tdg(b)
    circ_toffoli_gate.cx(c,b)
    circ_toffoli_gate.tdg(a)
    circ_toffoli_gate.tdg(b)
    circ_toffoli_gate.tdg(c)
    circ_toffoli_gate.cx(a,b)
    circ_toffoli_gate.cx(c,a)
    circ_toffoli_gate.h(a)
    circ_toffoli_gate.cx(b,c)
    circ_toffoli_gate.name = 'toffoli_gate'

def tr1_optimal(a,b,c):
    global circ_tr1_optimal
    circ_tr1_optimal = QuantumCircuit(3) #创建电路
    circ_tr1_optimal.h(a)
    circ_tr1_optimal.cx(b,a)
    circ_tr1_optimal.cx(a,c)
    circ_tr1_optimal.tdg(b)
    circ_tr1_optimal.t(a)
    circ_tr1_optimal.tdg(c)
    circ_tr1_optimal.cx(b,c)
    circ_tr1_optimal.cx(b,a)
    circ_tr1_optimal.tdg(c)
    circ_tr1_optimal.cx(a,c)
    circ_tr1_optimal.cx(c,b)
    circ_tr1_optimal.t(a)
    circ_tr1_optimal.h(a)
    circ_tr1_optimal.t(b)
    circ_tr1_optimal.t(c)
    circ_tr1_optimal.name = 'tr1_optimal'
#tr1_optimal_测试完成
def tr2_optimal(a,b,c):
    global circ_tr2_optimal
    circ_tr2_optimal = QuantumCircuit(3) #创建电路
    circ_tr2_optimal.h(a)
    circ_tr2_optimal.t(b)
    circ_tr2_optimal.tdg(c)
    circ_tr2_optimal.tdg(a)
    circ_tr2_optimal.cx(b,c)
    circ_tr2_optimal.cx(c,a)
    circ_tr2_optimal.cx(a,b)
    circ_tr2_optimal.t(a)
    circ_tr2_optimal.t(b)
    circ_tr2_optimal.tdg(c)
    circ_tr2_optimal.cx(c,b)
    circ_tr2_optimal.tdg(b)
    circ_tr2_optimal.cx(c,a)
    circ_tr2_optimal.cx(a,b)
    circ_tr2_optimal.h(a)
    circ_tr2_optimal.name = 'tr2_optimal'
#tr2_optimal_测试完成
def CA(a,b,c,d):
    global circ_CA
    circ_CA = QuantumCircuit(4) #创建电路
    circ_CA.cx(d,b)
    circ_CA.cx(b,a)
    circ_CA.h(d)
    circ_CA.tdg(a)
    circ_CA.cx(d,b)
    circ_CA.cx(d,a)
    circ_CA.t(a)
    circ_CA.t(b)
    circ_CA.cx(d,b)
    circ_CA.cx(b,a)
    circ_CA.tdg(a)
    circ_CA.tdg(b)
    circ_CA.tdg(d)
    circ_CA.cx(d,a)
    circ_CA.h(b)
    circ_CA.cx(c,b)
    circ_CA.h(d)
    circ_CA.cx(b,d)
    circ_CA.t(b)
    circ_CA.tdg(c)
    circ_CA.tdg(d)
    circ_CA.cx(c,d)
    circ_CA.cx(c,b)
    circ_CA.t(d)
    circ_CA.cx(b,d)
    circ_CA.cx(d,c)
    circ_CA.tdg(b)
    circ_CA.t(c)
    circ_CA.tdg(d)
    circ_CA.h(b)
    circ_CA.h(d)
    circ_CA.cx(d,a)
    circ_CA.t(a)
    circ_CA.t(b)
    circ_CA.t(d)
    circ_CA.cx(b,a)
    circ_CA.cx(d,b)
    circ_CA.tdg(a)
    circ_CA.tdg(b)
    circ_CA.cx(d,a)
    circ_CA.t(a)
    circ_CA.cx(d,b)
    circ_CA.cx(b,a)
    circ_CA.h(d)
    circ_CA.cx(d,b)
    circ_CA.name = 'CA'
#CA_测试完成
def M(n):
    global circ_M
    circ_M = QuantumCircuit(2*n+1)  # 创建电路
    for i in range(1,n+1,1):
        circ_M.ccx(0,n+i,i)
    circ_M.name = 'M'
#M_测试完成

def ADD(n):
    global circ_ADD
    pg1_optimal(0,1,2)
    tr2_optimal(0,1,2)
    circ_ADD = QuantumCircuit(2*n+1) #创建电路
    for i in range(2, 2 * n - 1, 2):
        circ_ADD.cx(i, i - 1)

    for i in range(2, 2 * n - 1, 2):
        circ_ADD.cx(i, i - 2)

    for i in range(2 * n - 2, -1, -2):
        circ_ADD.append(circ_pg1_optimal.to_instruction(), [i, i + 1, i + 2])

    for i in range(2, 2 * n - 1, 2):
        circ_ADD.append(circ_tr2_optimal.to_instruction(), [i, i + 1, i + 2])

    for i in range(3, 2 * n, 2):
        circ_ADD.cx(i, i + 1)

    for i in range(2 * n - 2, 3, -2):
        circ_ADD.cx(i, i - 2)

    for i in range(2, 2 * n - 1, 2):
        circ_ADD.cx(i, i - 1)
    circ_ADD.name = 'ADD'
#ADD_测试完成
def IADD(n):
    global circ_IADD
    tr1_optimal(0,1,2)
    pg2_optimal(0,1,2)
    circ_IADD = QuantumCircuit(2*n+1) #创建电路
    for i in range(2, 2 * n - 1, 2):
        circ_IADD.cx(i, i - 1)

    for i in range(2, 2 * n - 1, 2):
        circ_IADD.cx(i, i - 2)

    for i in range(2 * n - 2, -1, -2):
        circ_IADD.append(circ_tr1_optimal.to_instruction(), [i, i + 1, i + 2])

    for i in range(2, 2 * n - 1, 2):
        circ_IADD.append(circ_pg2_optimal.to_instruction(), [i, i + 1, i + 2])

    for i in range(3, 2 * n, 2):
        circ_IADD.cx(i, i + 1)

    for i in range(2 * n - 2, 3, -2):
        circ_IADD.cx(i, i - 2)

    for i in range(2, 2 * n - 1, 2):
        circ_IADD.cx(i, i - 1)

    circ_IADD.name = 'IADD'
#IADD_测试完成
def MADD(n):
    global circ_MADD
    pg1_optimal(0, 1, 2)
    tr2_optimal(0, 1, 2)
    circ_MADD = QuantumCircuit(2*n)
    for i in range(1, 2 * n - 2, 2):
        circ_MADD.cx(i, i - 1)

    circ_MADD.cx(3, 0)

    for i in range(5, 2 * n - 2, 2):
        circ_MADD.cx(i, i - 2)

    for i in range(2 * n - 3, 2, -2):
        circ_MADD.append(circ_pg1_optimal.to_instruction(), [i, i + 1, i + 2])

    circ_MADD.append(circ_pg1_optimal.to_instruction(), [0, 2, 3])

    for i in range(3, 2 * n - 2, 2):
        circ_MADD.append(circ_tr2_optimal.to_instruction(), [i, i + 1, i + 2])

    for i in range(4, 2 * n - 1, 2):
        circ_MADD.cx(i, i + 1)

    for i in range(2 * n - 3, 4, -2):
        circ_MADD.cx(i, i - 2)

    for i in range(3, 2 * n - 2, 2):
        circ_MADD.cx(i, i - 1)
    circ_MADD.name = 'MADD'
#MADD_测试完成
def MSUB(n):
    global circ_MSUB
    tr1_optimal(0, 1, 2)
    pg2_optimal(0, 1, 2)
    circ_MSUB = QuantumCircuit(2*n)
    for i in range(1, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 1)

    circ_MSUB.cx(3, 0)

    for i in range(5, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 2)

    for i in range(2 * n - 3, 2, -2):
        circ_MSUB.append(circ_tr1_optimal.to_instruction(), [i, i + 1, i + 2])

    circ_MSUB.append(circ_tr1_optimal.to_instruction(), [0, 2, 3])

    for i in range(3, 2 * n - 2, 2):
        circ_MSUB.append(circ_pg2_optimal.to_instruction(), [i, i + 1, i + 2])

    for i in range(4, 2 * n - 1, 2):
        circ_MSUB.cx(i, i + 1)

    for i in range(2 * n - 3, 4, -2):
        circ_MSUB.cx(i, i - 2)

    for i in range(3, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 1)
    circ_MSUB.name = 'MSUB'
#MSUB_测试完成
def CADD(n):
    global circ_CADD
    pg1_optimal(0, 1, 2)
    tr1_optimal(0, 1, 2)
    CA(0, 1, 2, 3)
    circ_CADD = QuantumCircuit(2*n+2)
    for i in range(3, 2 * n + 1, 2):
        circ_CADD.cx(i, i - 1)

    circ_CADD.ccx(0, 3, 1)

    for i in range(5, 2 * n + 1, 2):
        circ_CADD.cx(i, i - 2)

    for i in range(2 * n - 1, 2, -2):
        circ_CADD.append(circ_pg1_optimal.to_instruction(), [i, i + 1, i + 2])

    circ_CADD.append(circ_CA.to_instruction(), [0, 1, 2, 3])

    for i in range(5, 2 * n + 2, 2):
        circ_CADD.append(circ_tr1_optimal.to_instruction(), [i - 2, i - 1, i])
        circ_CADD.ccx(0, i, i - 1)

    for i in range(2 * n - 1, 4, -2):
        circ_CADD.cx(i, i - 2)

    for i in range(3, 2 * n, 2):
        circ_CADD.cx(i, i - 1)
    circ_CADD.name = 'CADD'
#CADD_测试完成
def CMADD(n):
    global circ_CMADD
    pg1_optimal(0, 1, 2)
    pg3_optimal(0, 1, 2)
    tr1_optimal(0, 1, 2)
    circ_CMADD = QuantumCircuit(2*n+1)

    for i in range(4, 2 * n - 1, 2):
        circ_CMADD.cx(i, i - 1)

    for i in range(4, 2 * n - 1, 2):
        circ_CMADD.cx(i, i - 2)

    for i in range(2 * n, 3, -2):
        circ_CMADD.append(circ_pg1_optimal.to_instruction(), [i - 2, i - 1, i])

    circ_CMADD.append(circ_pg3_optimal.to_instruction(), [0, 1, 2])

    for i in range(2, 2 * n - 1, 2):
        circ_CMADD.append(circ_tr1_optimal.to_instruction(), [i, i + 1, i + 2])
        circ_CMADD.ccx(0, i + 2, i + 1)

    for i in range(2 * n - 2, 3, -2):
        circ_CMADD.cx(i, i - 2)

    circ_CMADD.cx(0, 2)

    for i in range(4, 2 * n - 1, 2):
        circ_CMADD.cx(i, i - 1)

    circ_CMADD.name = 'CMADD'
#CMADD_测试完成
def CMSUB(n):
    global circ_CMSUB
    tr1_optimal(0, 1, 2)
    pg3_optimal(0, 1, 2)
    pg1_optimal(0, 1, 2)
    circ_CMSUB = QuantumCircuit(2*n+1)
    for i in range(4, 2 * n - 1, 2):
        circ_CMSUB.cx(i, i - 1)

    for i in range(4, 2 * n - 1, 2):
        circ_CMSUB.cx(i, i - 2)

    for i in range(2 * n, 3, -2):
        circ_CMSUB.append(circ_tr1_optimal.to_instruction(), [i - 2, i - 1, i])

    circ_CMSUB.append(circ_pg3_optimal.to_instruction(), [0, 1, 2])

    for i in range(2, 2 * n - 1, 2):
        circ_CMSUB.append(circ_pg1_optimal.to_instruction(), [i, i + 1, i + 2])
        circ_CMSUB.ccx(0, i + 2, i + 1)

    for i in range(2 * n - 2, 3, -2):
        circ_CMSUB.cx(i, i - 2)

    circ_CMSUB.cx(0, 2)

    for i in range(4, 2 * n - 1, 2):
        circ_CMSUB.cx(i, i - 1)
    circ_CMSUB.name = 'CMSUB'
#CMSUB_测试完成
def COM(n):
    global circ_COM
    tr1_optimal(0, 1, 2)
    pg1_optimal(0, 1, 2)
    circ_COM = QuantumCircuit(2*n+1)

    for i in range(2, 2 * n - 1, 2):
        circ_COM.cx(i, i - 1)

    for i in range(2, 2 * n - 1, 2):
        circ_COM.cx(i, i - 2)

    for i in range(2 * n - 2, -1, -2):
        circ_COM.append(circ_tr1_optimal.to_instruction(), [i, i + 1, i + 2])

    circ_COM.cx(2, 1)

    for i in range(2, 2 * n - 1, 2):
        circ_COM.append(circ_pg1_optimal.to_instruction(), [i, i + 1, i + 2])

    for i in range(2 * n - 2, 3, -2):
        circ_COM.cx(i, i - 2)

    for i in range(2, 2 * n - 1, 2):
        circ_COM.cx(i, i - 1)
    circ_COM.name = 'COM'
#COM_测试完成
def CAR(n):
    global circ_CAR
    pg1_optimal(0, 1, 2)
    tr1_optimal(0, 1, 2)
    circ_CAR = QuantumCircuit(2*n+1)

    for i in range(2, 2 * n - 1, 2):
        circ_CAR.cx(i, i - 1)

    for i in range(2, 2 * n - 1, 2):
        circ_CAR.cx(i, i - 2)

    for i in range(2 * n - 2, -1, -2):
        circ_CAR.append(circ_pg1_optimal.to_instruction(), [i, i + 1, i + 2])

    circ_CAR.cx(2, 1)

    for i in range(2, 2 * n - 1, 2):
        circ_CAR.append(circ_tr1_optimal.to_instruction(), [i, i + 1, i + 2])

    for i in range(2 * n - 2, 3, -2):
        circ_CAR.cx(i, i - 2)

    for i in range(2, 2 * n - 1, 2):
        circ_CAR.cx(i, i - 1)
    circ_CAR.name = 'CAR'
#CAR_测试完成
def MUL(m,n):
    global circ_MUL
    M(n)
    CADD(n)
    circ_MUL = QuantumCircuit(2 * (n + m))

    x = []
    x.append(m - 1)
    for i in range(2 * n):
        x.append(2 * m + i)

    x_add = []
    for i in range(m - 1):
        x_add.append([])

    for i in range(m - 1):
        x_add[i].append(m - 2 - i)
        x_add[i].append(2 * m - 2 - i)
        for j in range(n):
            x_add[i].append(2 * m - 1 + j - i)
            x_add[i].append(2 * m + n + j)

    circ_MUL.append(circ_M.to_instruction(), x)
    for i in range(m - 1):
        circ_MUL.append(circ_CADD.to_instruction(), x_add[i])
    circ_MUL.name = 'MUL'
#MUL_测试完成
def GNEQR(address):
    global circ_GNEQR
    def add_zeros(y, k):
        str_y = ''
        flag = k - len(y)
        if flag > 0:
            for i in range(flag):
                str_y = str_y + '0'
            y = str_y + y
        return y

    arr = Image.open(address)  # 目前都还是处理二值图像
    arr = np.array(arr)

    pixel_x = len(arr)  # 图片的x长度
    pixel_y = len(arr[0])  # 图片的y长度

    x = int(math.log2(pixel_x))  # x轴设置量子比特个数
    y = int(math.log2(pixel_y))  # y轴设置量子比特个数

    gate = MCXGate(x + y)
    circ_GNEQR = QuantumCircuit(x + y + 1)

    qr_all = []
    for i in range(x + y, -1, -1):
        qr_all.append(i)

    for i in range(x + y):
        circ_GNEQR.h(i + 1)

    for i in range(pixel_x):
        x_str = str(bin(i))
        x_str = x_str.replace('0b', '')
        x_str = add_zeros(x_str, x)
        for j in range(pixel_y):
            y_str = str(bin(j))
            y_str = y_str.replace('0b', '')
            y_str = add_zeros(y_str, y)
            com = str(arr[i][j]) + x_str + y_str
            circ_GNEQR.barrier()
            if arr[i][j] > 0:
                for q in range(len(com)):  # 必须是像素值大于0才添加，因此对于二值图像不可能添加非门到线路上，如果是像素大于二值，这里必须修改
                    a = com[q].find('0')
                    if a >= 0:
                        circ_GNEQR.x(q)

                circ_GNEQR.append(gate, qr_all)

                for q in range(len(com)):
                    a = com[q].find('0')
                    if a >= 0:
                        circ_GNEQR.x(q)
    circ_GNEQR.name = 'GNEQR'
    return x,y
    '''到这里已经完成图片的GNEQR编码，插入后续的量子线路处理，实现'''
#GNEQR_测试完成
def GNEQR_decode(x,y,dict_result):
    pixel_x = 2 ** x  # 图片的x长度
    pixel_y = 2 ** y  # 图片的y长度
    list_result = list(dict_result.items())
    Aux_arr = []
    for i in range(pixel_x):
        Aux_arr.append([])  # Aux_arr存储输出结果

    for i in range(pixel_x):
        for j in range(pixel_y):
            Aux_arr[i].append('')  # 辅助数组，存储输出结果图像编码
    flag = 0
    for i in range(pixel_x):
        for j in range(pixel_y):
            a = list_result[flag][0][::-1]
            flag = flag + 1
            int_x = eval('0b' + a[1:x + 1])
            int_y = eval('0b' + a[x + 1:x + y + 1])  # 这段的主要作用是根据坐标排布图片编码数组的顺序，方便直接调用draw
            a = a[0] + ',' + a[1:x + 1] + ',' + a[x + 1:x + y + 1]  # 切片，因为draw输入数据的格式类似于[0,000,000]
            Aux_arr[int_x][int_y] = Aux_arr[int_x][int_y] + a
    np.save('figure.npy', Aux_arr)  # 保存图像编码数据
#GNEQR_decode_测试完成