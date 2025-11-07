from qiskit import QuantumCircuit,Aer,execute
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
qasm = """
OPENQASM 2.0;
include "qelib1.inc";
gate toffoli_gate a, b, c {
  h a;
  t a;
  t b;
  t c;
  cx b, c;
  cx a, b;
  cx c, a;
  tdg b;
  cx c, b;
  tdg a;
  tdg b;
  tdg c;
  cx a, b;
  cx c, a;
  h a;
  cx b, c;
}
gate peres_gate a, b, c {
  h a;
  t b;
  t c;
  cx a, b;
  tdg b;
  cx c, a;
  tdg a;
  cx c, b;
  cx c, a;
  t b;
  t c;
  cx a, b;
  h a;
  tdg b;
}
gate another_toffoli_gate a, b, c {
  h b;
  t a;
  t b;
  t c;
  cx a, c;
  cx b, a;
  tdg a;
  cx c, b;
  cx c, a;
  tdg a;
  tdg b;
  tdg c;
  cx b, a;
  cx c, b;
  cx a, c;
  h b;
}
gate fredkin_gate a, b, c {
  cx a, b;
  h a;
  t a;
  t b;
  t c;
  cx b, c;
  cx a, b;
  cx c, a;
  tdg b;
  cx c, b;
  tdg a;
  tdg b;
  tdg c;
  cx a, b;
  cx c, a;
  h a;
  cx b, c;
  cx a, b;
}

gate tr1_optimal a, b, c {
  h a;
  cx b, a;
  cx a, c;
  tdg b;
  t a;
  tdg c;
  cx b, c;
  cx b, a;
  tdg c;
  cx a, c;
  cx c, b;
  t a;
  h a;
  t b;
  t c;
}

gate tr2_optimal a, b, c {
  h a;
  t b;
  tdg c;
  tdg a;
  cx b, c;
  cx c, a;
  cx a, b;
  t a;
  t b;
  tdg c;
  cx c, b;
  tdg b;
  cx c, a;
  cx a, b;
  h a;
}

gate two_bit_comparator a, b, c, d, e {
  cx c, b;
  cx c, a;
  tr1_optimal c, d, e;
  tr1_optimal a, b, c;
  tr1_optimal a, b, c;
  tr1_optimal c, d, e;
  cx c, a;
  cx c, b;
}
gate pg1_optimal a, b, c {
  h a;
  cx b, a;
  cx a, c;
  t a;
  tdg b;
  tdg c;
  cx b, c;
  cx b, a;
  t c;
  cx a, c;
  cx c, b;
  tdg a;
  t b;
  tdg c;
  h a;
}
gate pg2_optimal a, b, c {
  h a;
  tdg a;
  tdg b;
  tdg c;
  cx b, c;
  cx c, a;
  cx a, b;
  tdg a;
  t b;
  t c;
  cx c, b;
  t b;
  cx c, a;
  cx a, b;
  h a;
}
gate pg3_optimal a, b, c {
  h b;
  cx b, a;
  cx c, b;
  t a;
  cx c, a;
  tdg a;
  t b;
  tdg c;
  cx b, a;
  cx c, b;
  cx a, c;
  tdg a;
  tdg b;
  t c;
  h b;
}
qreg q[16];
creg c[1];

h q[0];
measure q[0] -> c[0];

// @columns [1]
"""
circuit = QuantumCircuit.from_qasm_str(qasm)
# '''print(circuit)                                  #线路'''
circuit.draw(output='mpl')

backend = Aer.get_backend('qasm_simulator')    #后台模拟器（qasm=本地模拟器）
job = execute(circuit, backend, shots=1000)  #execute函数会返回job对象，该对象包含了提交到后端编译器的任务信息。
dict_result = job.result().get_counts()   #字典

plot_histogram(dict_result)             #绘制直方图
plt.show()