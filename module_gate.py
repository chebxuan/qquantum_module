import numpy as np
from PIL import Image
from qiskit import QuantumCircuit
import math
from qiskit.circuit.library import MCXGate
import matplotlib.pyplot as plt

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

def Quantum_another_toffoli_gate(a,b,c):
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
    c_another_toffoli_gate = circ_another_toffoli_gate.to_gate()
    return c_another_toffoli_gate
def Quantum_fredkin_gate(a,b,c):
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
    c_fredkin_gate = circ_fredkin_gate.to_gate()
    return c_fredkin_gate
def Quantum_peres_gate(a,b,c):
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
    c_peres_gate = circ_peres_gate.to_gate()
    return c_peres_gate
def Quantum_pg1_optimal(a,b,c):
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
    c_pg1_optimal = circ_pg1_optimal.to_gate()
    return c_pg1_optimal
#pg1_optimal_测试完成
def Quantum_pg2_optimal(a,b,c):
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
    c_pg2_optimal = circ_pg2_optimal.to_gate()
    return c_pg2_optimal
#pg2_optimal_测试完成
def Quantum_pg3_optimal(a,b,c):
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
    c_pg3_optimal = circ_pg3_optimal.to_gate()
    return c_pg3_optimal
#pg3_optimal_测试完成
def Quantum_toffoli_gate(a,b,c):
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
    c_toffoli_gate = circ_toffoli_gate.to_gate()
    return c_toffoli_gate
def Quantum_tr1_optimal(a,b,c):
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
    c_tr1_optimal = circ_tr1_optimal.to_gate()
    return c_tr1_optimal
#tr1_optimal_测试完成
def Quantum_tr2_optimal(a,b,c):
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
    c_tr2_optimal = circ_tr2_optimal.to_gate()
    return c_tr2_optimal
#tr2_optimal_测试完成
def Quantum_CA(a,b,c,d):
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
    c_CA = circ_CA.to_gate()
    return c_CA
#CA_测试完成
def Quantum_M(n):
    circ_M = QuantumCircuit(2*n+1)  # 创建电路
    for i in range(1,n+1,1):
        circ_M.ccx(0,n+i,i)
    circ_M.name = 'M'
    c_M = circ_M.to_gate()
    return c_M
#M_测试完成


def Quantum_ADD(n):
    pg1_optimal = Quantum_pg1_optimal(0,1,2)
    tr2_optimal = Quantum_tr2_optimal(0,1,2)
    circ_ADD = QuantumCircuit(2*n+1) #创建电路
    for i in range(2, 2 * n - 1, 2):
        circ_ADD.cx(i, i - 1)

    for i in range(2, 2 * n - 1, 2):
        circ_ADD.cx(i, i - 2)

    for i in range(2 * n - 2, -1, -2):
        circ_ADD.append(pg1_optimal, [i, i + 1, i + 2])

    for i in range(2, 2 * n - 1, 2):
        circ_ADD.append(tr2_optimal, [i, i + 1, i + 2])

    for i in range(3, 2 * n, 2):
        circ_ADD.cx(i, i + 1)

    for i in range(2 * n - 2, 3, -2):
        circ_ADD.cx(i, i - 2)

    for i in range(2, 2 * n - 1, 2):
        circ_ADD.cx(i, i - 1)
    circ_ADD.name = 'ADD'
    c_ADD = circ_ADD.to_gate().control(1)
    return c_ADD
#ADD_测试完成
def Quantum_IADD(n):
    tr1_optimal = Quantum_tr1_optimal(0,1,2)
    pg2_optimal = Quantum_pg2_optimal(0,1,2)
    circ_IADD = QuantumCircuit(2*n+1) #创建电路
    for i in range(2, 2 * n - 1, 2):
        circ_IADD.cx(i, i - 1)

    for i in range(2, 2 * n - 1, 2):
        circ_IADD.cx(i, i - 2)

    for i in range(2 * n - 2, -1, -2):
        circ_IADD.append(tr1_optimal, [i, i + 1, i + 2])

    for i in range(2, 2 * n - 1, 2):
        circ_IADD.append(pg2_optimal, [i, i + 1, i + 2])

    for i in range(3, 2 * n, 2):
        circ_IADD.cx(i, i + 1)

    for i in range(2 * n - 2, 3, -2):
        circ_IADD.cx(i, i - 2)

    for i in range(2, 2 * n - 1, 2):
        circ_IADD.cx(i, i - 1)
    circ_IADD.name = 'IADD'
    c_IADD = circ_IADD.to_gate()
    return c_IADD
#IADD_测试完成
def Quantum_MADD(n):
    pg1_optimal = Quantum_pg1_optimal(0, 1, 2)
    tr2_optimal = Quantum_tr2_optimal(0, 1, 2)
    circ_MADD = QuantumCircuit(2*n)
    for i in range(1, 2 * n - 2, 2):
        circ_MADD.cx(i, i - 1)

    circ_MADD.cx(3, 0)

    for i in range(5, 2 * n - 2, 2):
        circ_MADD.cx(i, i - 2)

    for i in range(2 * n - 3, 2, -2):
        circ_MADD.append(pg1_optimal, [i, i + 1, i + 2])

    circ_MADD.append(pg1_optimal, [0, 2, 3])

    for i in range(3, 2 * n - 2, 2):
        circ_MADD.append(tr2_optimal, [i, i + 1, i + 2])

    for i in range(4, 2 * n - 1, 2):
        circ_MADD.cx(i, i + 1)

    for i in range(2 * n - 3, 4, -2):
        circ_MADD.cx(i, i - 2)

    for i in range(3, 2 * n - 2, 2):
        circ_MADD.cx(i, i - 1)
    circ_MADD.name = 'MADD'
    c_MADD = circ_MADD.to_gate()
    return c_MADD
#MADD_测试完成
def Quantum_MSUB(n):
    tr1_optimal = Quantum_tr1_optimal(0, 1, 2)
    pg2_optimal = Quantum_pg2_optimal(0, 1, 2)
    circ_MSUB = QuantumCircuit(2*n)
    for i in range(1, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 1)

    circ_MSUB.cx(3, 0)

    for i in range(5, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 2)

    for i in range(2 * n - 3, 2, -2):
        circ_MSUB.append(tr1_optimal, [i, i + 1, i + 2])

    circ_MSUB.append(tr1_optimal, [0, 2, 3])

    for i in range(3, 2 * n - 2, 2):
        circ_MSUB.append(pg2_optimal, [i, i + 1, i + 2])

    for i in range(4, 2 * n - 1, 2):
        circ_MSUB.cx(i, i + 1)

    for i in range(2 * n - 3, 4, -2):
        circ_MSUB.cx(i, i - 2)

    for i in range(3, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 1)
    circ_MSUB.name = 'MSUB'
    c_MSUB = circ_MSUB.to_gate()
    return c_MSUB
#MSUB_测试完成
def Quantum_CADD(n):
    pg1_optimal = Quantum_pg1_optimal(0, 1, 2)
    tr1_optimal = Quantum_tr1_optimal(0, 1, 2)
    CA = Quantum_CA(0, 1, 2, 3)
    circ_CADD = QuantumCircuit(2*n+2)
    for i in range(3, 2 * n + 1, 2):
        circ_CADD.cx(i, i - 1)

    circ_CADD.ccx(0, 3, 1)

    for i in range(5, 2 * n + 1, 2):
        circ_CADD.cx(i, i - 2)

    for i in range(2 * n - 1, 2, -2):
        circ_CADD.append(pg1_optimal, [i, i + 1, i + 2])

    circ_CADD.append(CA, [0, 1, 2, 3])

    for i in range(5, 2 * n + 2, 2):
        circ_CADD.append(tr1_optimal, [i - 2, i - 1, i])
        circ_CADD.ccx(0, i, i - 1)

    for i in range(2 * n - 1, 4, -2):
        circ_CADD.cx(i, i - 2)

    for i in range(3, 2 * n, 2):
        circ_CADD.cx(i, i - 1)
    circ_CADD.name = 'CADD'
    c_CADD = circ_CADD.to_gate()
    return c_CADD
#CADD_测试完成
def Quantum_CMADD(n):
    pg1_optimal = Quantum_pg1_optimal(0, 1, 2)
    pg3_optimal = Quantum_pg3_optimal(0, 1, 2)
    tr1_optimal = Quantum_tr1_optimal(0, 1, 2)
    circ_CMADD = QuantumCircuit(2*n+1)
    for i in range(4, 2 * n - 1, 2):
        circ_CMADD.cx(i, i - 1)

    for i in range(4, 2 * n - 1, 2):
        circ_CMADD.cx(i, i - 2)

    for i in range(2 * n, 3, -2):
        circ_CMADD.append(pg1_optimal, [i - 2, i - 1, i])

    circ_CMADD.append(pg3_optimal, [0, 1, 2])

    for i in range(2, 2 * n - 1, 2):
        circ_CMADD.append(tr1_optimal, [i, i + 1, i + 2])
        circ_CMADD.ccx(0, i + 2, i + 1)

    for i in range(2 * n - 2, 3, -2):
        circ_CMADD.cx(i, i - 2)

    circ_CMADD.cx(0, 2)

    for i in range(4, 2 * n - 1, 2):
        circ_CMADD.cx(i, i - 1)

    circ_CMADD.name = 'CMADD'
    c_CMADD = circ_CMADD.to_gate()
    return c_CMADD
#CMADD_测试完成
def Quantum_CMSUB(n):
    tr1_optimal = Quantum_tr1_optimal(0, 1, 2)
    pg3_optimal = Quantum_pg3_optimal(0, 1, 2)
    pg1_optimal = Quantum_pg1_optimal(0, 1, 2)
    circ_CMSUB = QuantumCircuit(2*n+1)
    for i in range(4, 2 * n - 1, 2):
        circ_CMSUB.cx(i, i - 1)

    for i in range(4, 2 * n - 1, 2):
        circ_CMSUB.cx(i, i - 2)

    for i in range(2 * n, 3, -2):
        circ_CMSUB.append(tr1_optimal, [i - 2, i - 1, i])

    circ_CMSUB.append(pg3_optimal, [0, 1, 2])

    for i in range(2, 2 * n - 1, 2):
        circ_CMSUB.append(pg1_optimal, [i, i + 1, i + 2])
        circ_CMSUB.ccx(0, i + 2, i + 1)

    for i in range(2 * n - 2, 3, -2):
        circ_CMSUB.cx(i, i - 2)

    circ_CMSUB.cx(0, 2)

    for i in range(4, 2 * n - 1, 2):
        circ_CMSUB.cx(i, i - 1)
    circ_CMSUB.name = 'CMSUB'
    c_CMSUB = circ_CMSUB.to_gate()
    return c_CMSUB
#CMSUB_测试完成
def Quantum_COM(n):
    tr1_optimal = Quantum_tr1_optimal(0, 1, 2)
    pg1_optimal = Quantum_pg1_optimal(0, 1, 2)
    circ_COM = QuantumCircuit(2*n+1)

    for i in range(2, 2 * n - 1, 2):
        circ_COM.cx(i, i - 1)

    for i in range(2, 2 * n - 1, 2):
        circ_COM.cx(i, i - 2)

    for i in range(2 * n - 2, -1, -2):
        circ_COM.append(tr1_optimal, [i, i + 1, i + 2])

    circ_COM.cx(2, 1)

    for i in range(2, 2 * n - 1, 2):
        circ_COM.append(pg1_optimal, [i, i + 1, i + 2])

    for i in range(2 * n - 2, 3, -2):
        circ_COM.cx(i, i - 2)

    for i in range(2, 2 * n - 1, 2):
        circ_COM.cx(i, i - 1)
    circ_COM.name = 'COM'
    c_COM = circ_COM.to_gate()
    return c_COM
#COM_测试完成
def Quantum_CAR(n):
    pg1_optimal = Quantum_pg1_optimal(0, 1, 2)
    tr1_optimal = Quantum_tr1_optimal(0, 1, 2)
    circ_CAR = QuantumCircuit(2*n+1)

    for i in range(2, 2 * n - 1, 2):
        circ_CAR.cx(i, i - 1)

    for i in range(2, 2 * n - 1, 2):
        circ_CAR.cx(i, i - 2)

    for i in range(2 * n - 2, -1, -2):
        circ_CAR.append(pg1_optimal, [i, i + 1, i + 2])

    circ_CAR.cx(2, 1)

    for i in range(2, 2 * n - 1, 2):
        circ_CAR.append(tr1_optimal, [i, i + 1, i + 2])

    for i in range(2 * n - 2, 3, -2):
        circ_CAR.cx(i, i - 2)

    for i in range(2, 2 * n - 1, 2):
        circ_CAR.cx(i, i - 1)
    circ_CAR.name = 'CAR'
    c_CAR = circ_CAR.to_gate()
    return c_CAR
#CAR_测试完成
def Quantum_MUL(m,n):
    M = Quantum_M(n)
    CADD = Quantum_CADD(n)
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

    circ_MUL.append(M, x)
    for i in range(m - 1):
        circ_MUL.append(CADD, x_add[i])
    circ_MUL.name = 'MUL'
    c_MUL = circ_MUL.to_gate()
    return c_MUL
#MUL_测试完成

'''新增加受控门，控制位在数组最前面'''
def Quantum_C2MSUB(n):
    tr1_optimal = Quantum_tr1_optimal(0, 1, 2)
    pg2_optimal = Quantum_pg2_optimal(0, 1, 2)
    circ_MSUB = QuantumCircuit(2*n)
    for i in range(1, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 1)

    circ_MSUB.cx(3, 0)

    for i in range(5, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 2)

    for i in range(2 * n - 3, 2, -2):
        circ_MSUB.append(tr1_optimal, [i, i + 1, i + 2])

    circ_MSUB.append(tr1_optimal, [0, 2, 3])

    for i in range(3, 2 * n - 2, 2):
        circ_MSUB.append(pg2_optimal, [i, i + 1, i + 2])

    for i in range(4, 2 * n - 1, 2):
        circ_MSUB.cx(i, i + 1)

    for i in range(2 * n - 3, 4, -2):
        circ_MSUB.cx(i, i - 2)

    for i in range(3, 2 * n - 2, 2):
        circ_MSUB.cx(i, i - 1)
    circ_MSUB.name = 'MSUB'
    c_MSUB = circ_MSUB.to_gate().control(2,ctrl_state='10')
    return c_MSUB
#C2MSUB_测试完成

def Quantum_CMUL(m,n):
    M = Quantum_M(n)
    CADD = Quantum_CADD(n)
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

    circ_MUL.append(M, x)
    for i in range(m - 1):
        circ_MUL.append(CADD, x_add[i])
    circ_MUL.name = 'MUL'
    c_MUL = circ_MUL.to_gate().control(1)
    return c_MUL
#MUL_测试完成

'''
qc1 = QuantumCircuit(10)
MUL = Quantum_MUL(3,2)
qc1.append(MUL, [0, 1, 2,3,4,5,6,7,8,9])
qc1.draw()
plt.show()
'''

'''修改后的'''
def draw(name):
    a = np.load('figure.npy')
    aux_array = []
    print("Measurement results:")
    print(a)
    for i in range(len(a)):
        aux_array.append([])        #创建辅助数组，以按编码顺序存储图像数据

    for i in range(len(a)):
        for j in range(len(a[i])):
            aux_array[i].append(0)

    for i in range(len(a)):
        for j in range(len(a[i])):
            coord = a[i][j].split(',')
            val = eval('0b' + coord[0])
            x_str = eval('0b' + coord[1])
            y_str = eval('0b' + coord[2])
            aux_array[x_str][y_str] = val

    aux_array = np.array(aux_array)     #将数组类型转化为np.array，以符合numpy图片读取格式
    print("Resulting Image:")
    print(aux_array)
    image = Image.fromarray(np.uint8(aux_array))      #构建图像格式
    image.show()
    image = image.convert("L")              #灰度图像
    image.save("C:/Users/Windows/Desktop/"+name+".bmp")     #图片存储以及命名
#绘图并保存

def GNEQR(m,address):                #与第一个GNEQR(二值图)不同，这个支持8位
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
    print("Original image:")
    print(arr)
    pixel_x = len(arr)  # 图片的x长度
    pixel_y = len(arr[0])  # 图片的y长度

    x = int(math.log2(pixel_x))  # x轴设置量子比特个数
    y = int(math.log2(pixel_y))  # y轴设置量子比特个数

    # print(arr)
    # print(pixel_x,pixel_y,x,y)
    circ_GNEQR = QuantumCircuit(x + y + m)

    qr_all = []
    for i in range(x+y):
        qr_all.append(i+m)

    for i in range(x+y):
        circ_GNEQR.h(i+m)

    for i in range(pixel_x):
        x_str = str(bin(i))
        x_str = x_str.replace('0b', '')
        x_str = add_zeros(x_str,x)
        for j in range(pixel_y):
            y_str = str(bin(j))
            y_str = y_str.replace('0b', '')
            y_str = add_zeros(y_str, y)

            m_str = str(bin(arr[i][j]))
            m_str = m_str.replace('0b', '')
            m_str = add_zeros(m_str,m)

            com_xy = x_str + y_str
            com = m_str + com_xy
            # print(com_xy)
            gate = MCXGate(x + y, ctrl_state=com_xy[::-1])      #为了使字符串按 x(高->低) + y(高->低) 的顺序赋予控制位
            if arr[i][j]>0:
                for q in range(len(m_str)):           #必须是像素值大于0才添加
                    a = com[q].find('1')                #定位字符串中的1，位置是q
                    if a >= 0:
                        qr_all.append(q)
                        # print(qr_all)
                        circ_GNEQR.append(gate,qr_all)
                        qr_all.pop()
    circ_GNEQR.name = 'GNEQR'
    return x,y
    '''到这里已经完成图片的GNEQR编码，插入后续的量子线路处理，实现'''
#GNEQR_测试完成

def GNEQR_decode(m,x,y,dict_result):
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
            int_x = eval('0b' + a[m:x + m])
            int_y = eval('0b' + a[x + m:x + y + m])  # 这段的主要作用是根据坐标排布图片编码数组的顺序，方便直接调用draw
            a = a[0:m] + ',' + a[m:x + m] + ',' + a[x + m:x + y + m]  # 切片，因为draw输入数据的格式类似于[0,000,000]
            Aux_arr[int_x][int_y] = Aux_arr[int_x][int_y] + a
    # print("输出图像(2进制)")
    # print(Aux_arr)
    np.save('figure.npy', Aux_arr)  # 保存图像编码数据
#GNEQR_decode_测试完成