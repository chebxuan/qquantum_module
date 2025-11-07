import os
import psutil

def float_info():
    pid = os.getpid()
    p = psutil.Process(pid)
    info_start = p.memory_full_info().uss / (1024**3)
    a = [i for i in range(10000)]
    info_end = p.memory_full_info().uss / (1024**3)
    print("程序占用了内存" + str(info_end - info_start) + "KB")
    return float_info
print(float_info())