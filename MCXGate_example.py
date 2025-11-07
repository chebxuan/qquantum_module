from qiskit.circuit.library import MCXGate
import matplotlib.pyplot as plt
gate = MCXGate(6)

from qiskit import QuantumCircuit
circuit = QuantumCircuit(7)
circuit.append(gate, [0, 1, 4, 2, 3, 5, 6])
circuit.draw('mpl')
plt.show()