# 导入Aer
from qiskit import Aer
from qiskit import QuantumCircuit
import  matplotlib.pyplot as plt
from qiskit.visualization import plot_state_city
from  qiskit.visualization import plot_histogram

backend = Aer.get_backend('statevector_simulator')
circ = QuantumCircuit(3)
circ.h(0)
circ.cx(0,1)
circ.cx(0,2)
circ.draw('mpl')                   #画出量子线路图

job = backend.run(circ)             # 在statevector后端编译器上运行量子电路
result = job.result()
outputstate = result.get_statevector(circ,decimals=3) #返回量子电路的状态向量
plot_histogram(result.get_counts(), title='Bell-State counts')        #直方图
# plot_state_city(outputstate)
plt.show()
