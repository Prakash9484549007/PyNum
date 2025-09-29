import numpy as np

arr1 = np.array([1, 2, 3, 4, 5])

print(arr1.ndim)
print(arr1.shape)

array2 = np.array([["A", "B", "C"],
                   ["D", "E", "F"],
                   ["G", "H", "I"]])

print(array2.ndim)
print(array2.shape)

array2 = np.array([["A", "B", "C"],
                   ["D", "E", "F"]])

print(array2.ndim)
print(array2.shape)

array3 = np.array([[["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]],
                  [["J", "K", "L"], ["M", "N", "O"], ["P", "Q", "R"]],
                  [["S", "T", "U"], ["V", "W", "X"], ["Y", "Z", "0"]],
                  [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]]])

print(array3.ndim)
print(array3.shape)
print(array3[0, 2, 1])

word = array3[1, 2, 2] + array3[2, 0, 2] + array3[1, 1, 1]

print(word)