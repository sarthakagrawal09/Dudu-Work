import numpy as np

A = np.array([5,6,7,8,9,3,4,5])
B = np.array(([45,67,89],[22,33,44],[6,88,99],[12,33,44]))

print(A)
print(B)

print(A[1])
print(A[2:])

print(B[1][1])
print(B[1][1:])


for J in B:
    print(J)
print(B[1:])