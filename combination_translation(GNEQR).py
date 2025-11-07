from function import module
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute, ClassicalRegister
import matplotlib.pyplot as plt

m = 1  # 即二值图像
x, y = module.GNEQR(
    "C:/Users/Windows/Desktop/Figure22(a).bmp")  # GNEQR编码，参数(bmo图片地址)，返回(x轴量子比特数，y轴量子比特数),暂时只能用一位的BMP图像，并且1代表黑色，0代表白色
module.CMADD(y - 1)
qr = QuantumRegister(m + x + 2 * y - 2)
qc = ClassicalRegister(m + x + y)
circuit = QuantumCircuit(qr, qc)
ar1 = []
ar2 = []
ar3 = []
module.MADD(y - 2)
module.CMADD(y - 2)

for i in range(3):
    circuit.x(qr[m+x+2*y-7+2*i])

for i in range(x + m + 2):
    ar1.append(qr[i])

for i in range(y - 2):
    ar1.append(qr[m + x + 2 + 2*i])  # GNEQR添加输入(ar1)

for i in range(2*(y - 2)):
    ar2.append(qr[m + x + 2 + i])

ar3.append(m + x)
for i in range(2*(y - 2)):
    ar3.append(qr[m + x + 2 + i])

circuit.append(module.circ_GNEQR.to_instruction(), ar1)  # GNEQR 编码,按1位像素+x轴量子线路+y轴量子线路的顺序排布
circuit.append(module.circ_MADD.to_instruction(), ar2)
circuit.append(module.circ_CMADD.to_instruction(), ar3)

for i in range(x + m + 2):
    circuit.measure(qr[i], qc[i])

for i in range(y - 2):
    circuit.measure(qr[m + x + 2 + 2*i], qc[x + m + 2 + i])
backend = Aer.get_backend('qasm_simulator')  # 本地实现

job = execute(circuit, backend, shots=100000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()  # 输出字典形式，统计某个结果出现次数
module.GNEQR_decode(x, y, dict_result)  # GNEQR解码，参数(x轴量子比特数，y轴量子比特数，字典输出)

circuit.draw(output='mpl')
plt.show()
module.draw("OUTPUT")  # 保存图像