from function import module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
x,y = module.GNEQR("C:/Users/Windows/Desktop/Figure24(a).bmp")      #GNEQR编码，参数(bmo图片地址)，返回(x轴量子比特数，y轴量子比特数),暂时只能用一位的BMP图像，并且1代表黑色，0代表白色
qr = QuantumRegister(x + y + 1)
qc = ClassicalRegister(x + y + 1)
circuit = QuantumCircuit(qr, qc)
ar = []

for i in range(x + y + 1):
    ar.append(qr[i])

circuit.append(module.circ_GNEQR.to_instruction(), ar)  #GNEQR 编码,按1位像素+x轴量子线路+y轴量子线路的顺序排布

for i in range(x + y + 1):
    circuit.measure(qr[i], qc[i])  #根据线路输出端顺序的不同，需要注意测量的排布，目前是 像素+y轴+x轴排布

backend = Aer.get_backend('qasm_simulator')  # 本地实现
job = execute(circuit, backend, shots=100000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()     #输出字典形式，统计某个结果出现次数
module.GNEQR_decode(x,y,dict_result)            #GNEQR解码，参数(x轴量子比特数，y轴量子比特数，字典输出)
circuit.draw(output='mpl')
plt.show()
module.draw("test(24a)")  #保存图像