from qiskit import QuantumRegister,QuantumCircuit
import matplotlib.pyplot as plt

'''
#4bit  偶
b = QuantumRegister(4)
circuit = QuantumCircuit(b)

circuit.swap(b[1],b[2])

circuit.draw(output='mpl')
plt.show()
'''

'''
#6bit 奇
b = QuantumRegister(6)
circuit = QuantumCircuit(b)

circuit.swap(b[2],b[4])
circuit.swap(b[1],b[2])

circuit.swap(b[1],b[3])

circuit.draw(output='mpl')
plt.show()
'''


'''#8bit 偶
b = QuantumRegister(8)
circuit = QuantumCircuit(b)

circuit.swap(b[3],b[6])
circuit.swap(b[2],b[4])
circuit.swap(b[1],b[2])

circuit.swap(b[3],b[5])

circuit.draw(output='mpl')
plt.show()'''



'''#10bit 奇
b = QuantumRegister(10)
circuit = QuantumCircuit(b)

circuit.swap(b[4],b[8])
circuit.swap(b[3],b[6])
circuit.swap(b[2],b[4])
circuit.swap(b[1],b[2])

circuit.swap(b[1],b[7])
circuit.swap(b[1],b[5])

circuit.draw(output='mpl')
plt.show()'''


'''
#12bit 偶
b = QuantumRegister(12)
circuit = QuantumCircuit(b)

circuit.swap(b[5],b[10])
circuit.swap(b[4],b[8])
circuit.swap(b[3],b[6])
circuit.swap(b[2],b[4])
circuit.swap(b[1],b[2])

circuit.swap(b[1],b[3])
circuit.swap(b[3],b[7])
circuit.swap(b[5],b[7])
circuit.swap(b[7],b[9])

circuit.draw(output='mpl')
plt.show()
'''





