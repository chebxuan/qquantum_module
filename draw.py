import numpy as np
from PIL import Image

a= np.load('figure.npy')
print(a)
aux_array = []

for i in range(len(a)):
    aux_array.append([])

for i in range(len(a)):
    for j in range(len(a[i])):
        aux_array[i].append(0)

for i in range(len(a)):
    for j in range(len(a[i])):
        coord = a[i][j].split(',')
        val= eval(coord[0])
        x_str = eval('0b' + coord[1])
        y_str = eval('0b' + coord[2])
        if val == 0:
            aux_array[x_str][y_str] = 255
        else:
            aux_array[x_str][y_str] = 0

aux_array = np.array(aux_array)

image = Image.fromarray(aux_array)
image.show()
image = image.convert("L")
image.save("C:/Users/Windows/Desktop/二值图像17.bmp")

