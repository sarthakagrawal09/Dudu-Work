import numpy as np

#1d array
A = np.array([1,2,3,4,5])
print(A)
print(A.max())
print(A.min())

#2d array (ye vala tarika puri matrix mei se smallest aur largest value dega)
B = np.array(([5,6,7,8,9],[7,12,45,78,90],[45,12,67,12,89]))
print(B)
print(B.max())
print(B.min())

#2d array (using axis)
B = np.array(([5,6,7,8,9],[7,12,45,78,90],[45,12,67,12,89]))
print(B)
print(B.max(axis=1))
print(B.min(axis=1))
