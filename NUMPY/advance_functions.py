import numpy as np



# #where function
a = np.arange(12)
print(a)
b = np.where(a<6,a,5*a)
print(b)

X = np.arange(12)
print(X)
Y = np.where(X<=5,X,X*100)
print(Y)



# # # Sorting by order
data_type = np.dtype([('name','S20'),('marks',int)])
arr = np.array([('Mukesh',200),('John',251),('Tony',100)], dtype = data_type)
print("Sorting data by ordered name")
print(np.sort(arr, order = "name"))  #name ke basis pr sorting
print("Sorting data by ordered marks")
print(np.sort(arr, order = "marks")) #marks ke basis pr sorting




# #argsort function jo index dega
M = np.array([90,29,89,12])
print("Original array: \n", M)
sort_ind = np.argsort(M)
print("Printing indices of sorted data:\n", sort_ind)
sort_M = M[sort_ind]
print(sort_M)



# #unique function
Z = np.unique([1,2,3,4,3,6,2,4])
print(Z)
T = np.unique([1,2,3,4,3,6,2,4], return_index = True)
print(T)
R = np.unique([1,2,3,4,3,6,2,4], return_counts= True)
print(R)
P = np.unique([1,2,3,4,3,6,2,4], return_inverse= True)
print(P)




#argmax function: jo maximum array hoga uska index dega
O = np.array([1,2,42,4])
print(O)
W = np.argmax(O)
print(W)


