from function import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt

m=1     #即二值图像
x,y = module.GNEQR("C:/Users/Windows/Desktop/Figure24(a).bmp")      #GNEQR编码，参数(bmo图片地址)，返回(x轴量子比特数，y轴量子比特数),暂时只能用一位的BMP图像，并且1代表黑色，0代表白色
module.CAR(y)
module.ADD(y)
qr = QuantumRegister(x + 2*y + 2*m + 1)
qc = ClassicalRegister(x + y + 1)
circuit = QuantumCircuit(qr, qc)
ar1 = []
ar2 = []

for i in range(x + 1):
    ar1.append(qr[m+i])

for i in range(y):
    ar1.append(qr[2*m+x+1+2*i])                       #GNEQR添加输入(ar1)

for i in range(1+2*y):
    ar2.append(qr[2*m+x+i])                         #car添加输入(ar2)

circuit.x(2*m+x)

for i in range(2):
    circuit.x(qr[x + 2*y + 2*m - 2 + 2*i])                   #循环移位个数(3 = 2位1)

circuit.append(module.circ_GNEQR.to_instruction(), ar1)  #GNEQR 编码,按1位像素+x轴量子线路+y轴量子线路的顺序排布
circuit.append(module.circ_CAR.to_instruction(), ar2)
for i in range(m):
    circuit.ccx(qr[x+2 * m], qr[m + i], qr[i])
circuit.append(module.circ_ADD.to_instruction(), ar2)

circuit.measure(qr[0],qc[0])

for i in range(x):
    circuit.measure(qr[2*m+i],qc[1+i])

for i in range(y):
    circuit.measure(qr[2*m+x+1+2*i],qc[1+x+i])

backend = Aer.get_backend('qasm_simulator')  # 本地实现
job = execute(circuit, backend, shots=100000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()     #输出字典形式，统计某个结果出现次数
module.GNEQR_decode(x,y,dict_result)            #GNEQR解码，参数(x轴量子比特数，y轴量子比特数，字典输出)
# circuit.draw(output='mpl')
# plt.show()
module.draw("OUTPUT")  #保存图像