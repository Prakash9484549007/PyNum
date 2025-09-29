# comparison operators
import numpy as np

scores = np.array([90, 25, 67, 45, 80])

# if condition match: true if not match: false
print(scores == 80, scores > 80, scores < 67)

scores[scores >= 60] = 99
print(scores)