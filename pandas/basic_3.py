import pandas as pd

L = {'Rice': 800, 'Wheat': 2000, 'Jawar': 670, 'Corn': 900}
S = pd.Series(L)
print(S)
print(S[2])
print(S[2:])
print(S['Wheat'])
print(S['Wheat':'Jawar'])
print(S[1,3])
print(S[1,3,2])
print(S[[1,3]])