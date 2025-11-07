from function import module
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute, ClassicalRegister
import matplotlib.pyplot as plt
from DLT_function import DLT_module
m=8
x, y = DLT_module.GNEQR(m,"C:/Users/Windows/Desktop/husfen.bmp")  # GNEQR编码，参数(bmo图片地址)，返回(x轴量子比特数，y轴量子比特数),8位
qr = QuantumRegister(x + y + 2*m)         #暂定二值图像
qc = ClassicalRegister(x + y + m)
circuit = QuantumCircuit(qr, qc)
module.MSUB(m)                              #不能忘记交叉

ar1 = []
ar2 = []
for i in range(0,2*m-1,2):
    circuit.x(qr[i])

for i in range(1,2*m,2):
    ar1.append(qr[i])

for i in range(x + y):
    ar1.append(qr[2*m+i])  # GNEQR添加输入(ar1)

for i in range(2*m):
    ar2.append(qr[i])

circuit.append(DLT_module.circ_GNEQR.to_instruction(), ar1)
circuit.append(module.circ_MSUB.to_instruction(),ar2)

circuit.barrier()

for i in range(m):
    circuit.measure(qr[2*i],qc[i])

for i in range(x+y):
    circuit.measure(qr[2*m+i],qc[m+i])

backend = Aer.get_backend('qasm_simulator')  # 本地实现
job = execute(circuit, backend, shots=100000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()     #输出字典形式，统计某个结果出现次数
DLT_module.GNEQR_decode(m,x,y,dict_result)            #GNEQR解码，参数(x轴量子比特数，y轴量子比特数，字典输出)
circuit.draw(output='mpl')
plt.show()
DLT_module.draw("OUTPUT")  #保存图像