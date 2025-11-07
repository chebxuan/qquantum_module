'''

import numpy as np
from PIL import Image

def brenner(img):
#:param img:narray 二维灰度图像
#return: float 图像约清晰越大
    img = Image.open(img)
    img = np.array(img)
    shape = np.shape(img)
    out = 0
    for x in range(0, shape[0]-2):
     for y in range(0, shape[1]):
            out+=(int(img[x+2,y])-int(img[x,y]))**2
    return out


print('原始图像',brenner("C:/Users/Windows/Desktop/grayscale.bmp"))
print('输出图像',brenner("C:/Users/Windows/Desktop/test_part2.bmp"))

'''


