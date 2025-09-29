import numpy as np

arr = np.array([1, 2, 3])

print(arr + 2)
print(arr - 2)
print(arr * 2)
print(arr / 2)
print(arr ** 2)
print(arr ** 5)

arr2 = np.array([4, 5, 6])

# vectorized operations
print("-"*20)
print(arr + arr2)
print(np.sqrt(arr2))
print(np.pi)


radii = np.array([4, 5, 6])

print(np.pi * radii ** 2)  # Area of circles with given radii


print(arr + arr2)
print(arr - arr2)
print(arr * arr2)
print(arr / arr2)
print(arr ** arr2)