from DLT_function import DLT_module
from qiskit import QuantumRegister,QuantumCircuit,Aer,execute,ClassicalRegister
import matplotlib.pyplot as plt
m=8
x,y = DLT_module.GNEQR(m,"C:/Users/Windows/Desktop/husfen.bmp")      #GNEQR编码，参数(bmo图片地址)，返回(x轴量子比特数，y轴量子比特数)，8位
qr = QuantumRegister(x + y + m)
qc = ClassicalRegister(x + y + m)
circuit = QuantumCircuit(qr, qc)
ar = []

for i in range(x + y + m):
    ar.append(qr[i])

circuit.append(DLT_module.circ_GNEQR.to_instruction(), ar)  #GNEQR 编码,按m位像素+x轴量子线路+y轴量子线路的顺序排布


circuit.barrier()
for i in range(x+y+m):
    circuit.measure(qr[i], qc[i])  #根据线路输出端顺序的不同，需要注意测量的排布，目前是 像素+x轴+y轴排布
circuit.draw(output='mpl')
plt.show()
print("线路搭建完成")

'''到这里开始输出结果的GNEQR解码'''
backend = Aer.get_backend('qasm_simulator')  # 本地实现
job = execute(circuit, backend, shots=10000)  # execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()     #输出字典形式，统计某个结果出现次数
DLT_module.GNEQR_decode(m,x,y,dict_result)            #GNEQR解码，参数(x轴量子比特数，y轴量子比特数，字典输出)
DLT_module.draw("OUTPUT")  #保存图像

