import numpy as np
from PIL import Image
import math
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
from qiskit.circuit.library import MCXGate
arr = Image.open("C:/Users/Windows/Desktop/TEST.bmp").convert("RGB")       #目前都还是处理二值图像
arr = np.array(arr,dtype=np.uint8)
print(arr)
