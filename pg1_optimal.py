from qiskit import QuantumCircuit,QuantumRegister
import matplotlib.pyplot as plt
def pg1_optimal(a,b,c):
    global circ_pg1_optimal
    qr1 = QuantumRegister(3)
    circ_pg1_optimal = QuantumCircuit(qr1) #创建电路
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

pg1_optimal(0,1,2)
#
# qr2 = QuantumRegister(3)
# circ2 = QuantumCircuit(qr2)
# circ2.h(qr2[1])
# circ2.cx(qr2[1], qr2[0])
#
#
# circ2.append(circ_pg1_optimal.to_instruction(),[qr2[0],qr2[1],qr2[2]])
#
# circ2.draw(output='mpl')
# plt.show()