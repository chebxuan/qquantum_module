import numpy as np
from PIL import Image


arr1 = Image.open("C:/Users/Windows/Desktop/OUTPUT.bmp")        #目前都还是处理二值图像
arr1 = np.array(arr1)

arr = Image.open("C:/Users/Windows/Desktop/test.bmp")        #目前都还是处理二值图像
arr = np.array(arr)

print('OUTPUT',arr1)
print('test',arr)