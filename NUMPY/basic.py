import numpy as np

arr = np.array([1,2,3,4])
print(arr)
print(arr*2)


a1 = np.array([1,2,3,4])
a2 = np.array([5,2,4,5])
print(a1+a2)


a3 = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(a3)


a3 = np.array([[1,2,3],[4,5,6],[7,8,9]])
a4 = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(a3+a4)
print(a3@a4)  #isse matrix multiplication hoga


print(a1.ndim)
print(a3.ndim)
# ndim dimension batayega konsa array hai jaise 1d,2d

