from qiskit import QuantumCircuit, Aer, execute
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])
qc.draw(output='mpl')              #绘制量子线路图

backend = Aer.get_backend('ibmq_qasm_simulator')    #基础实现
job = execute(qc, backend)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。

dict_result = job.result().get_counts()   #输出字典{'11': 487, '00': 537}
#print(dict_result)
plot_histogram(dict_result)                 #直方图
'''x = ['00', '01', '10', '11']
data = []
for i in range(len(x)):
    try:
        data.append(dict_result[x[i]])      #直方图可视化
        print(dict_result[x[i]])
    except:
        data.append(0)
plt.bar(x, data)'''
plt.show()
