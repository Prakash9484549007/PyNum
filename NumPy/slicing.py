import numpy as np

array = np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12],
                 [13, 14, 15, 16]])

# print(array)
# print(array.ndim)

# ARRAY[START:END:STEP]

print(array[0])
print("-"*20)
print(array[1:4])
print("-"*20)
print(array[0:4:2])
print("-"*20)
print(array[:, 1])
print("-"*20)
print(array[:, 0])
print("-"*20)
print(array[:, -1])
print("-"*20)
print(array[:, 0:3])
print("-"*20)
print(array[:, 1:2])
print("-"*20)
# [pehle row select kari fir column]
print(array[2:, 0:2])
print("-"*20)
print(array[2:, 2:])