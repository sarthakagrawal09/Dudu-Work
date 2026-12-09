import numpy as np

# 1d array
A = np.array([5,6,78,2])
B = np.array([12,32,4,5])
C = np.concatenate((A,B))
print(C)


# 2d array
D = np.array(([1,2,3],[4,5,6]))
E = np.array(([7,7],[2,1]))
F = np.concatenate((D,E), axis=1)
print(F)


#reshaping arrays
A = np.array([1,2,3,4,5,6,7,8,9,0])
B = A.reshape((1,10))
print(A)
print(B)


#spliting arrays

