import numpy as np

# Array Slicing

a = np.array([(1, 2, 3), (4, 5, 6)])
print(a)
print()

print(a[1])
print(a[0, 1])
print(a[1, 2])

a = np.array([(1, 2, 3), (4, 5, 6)])
print(a)
print()

a[:, 1:]