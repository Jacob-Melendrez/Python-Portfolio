import numpy as np 

arr = np.array(
    [[1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]]
)

print()
print(arr.dtype)
print(arr.shape)
print(arr.ndim)
print(arr.flatten())
print(arr.tolist())
print(np.log(arr))
print(np.floor(6.9))
print(np.ceil(6.9))
print(np.zeros((3,2)))
print(np.full((5, 3), 8))
print(arr.max())
print(arr.min())
print(arr.mean())
print(arr.std())
print(arr.T)
print(arr.size)
print()


# Create a 2D array by passing a list of lists to np.array() function.
arr_2d = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
print(arr_2d)
arr_2d = arr_2d.reshape(1,8)
print()
print(arr_2d)

# Array Slicing

a = np.array([(1, 2, 3), (4, 5, 6)])
print(a)
print()

print(a[1])
print(a[0, 1])
print(a[1, 2])