from PIL import Image
import numpy as np
# aux_array = np.array(
# [[0,10,20,30],
#  [32,46,60,74],
#  [88,102,116,127],
#  [230,240,250,255]]
# )
aux_array = np.array(
[[[12,4,9],[1,11,6]],
 [[1,5,15],[6,12,1]]]
)
# 将数组类型转化为np.array，以符合numpy图片读取格式
print("输出图像")
print(aux_array)
image = Image.fromarray(np.uint8(aux_array))  # 构建图像格式
image.show()
image = image.convert("RGB")  # 灰度图像
image.save("C:/Users/Windows/Desktop/" + '123' + ".bmp")  # 图片存储以及命名