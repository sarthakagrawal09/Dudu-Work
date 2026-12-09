import pandas as pd

d = {'Rice': 300, 'Wheat': 700, 'Bajra': 800, 'Ragi': 900, 'Jawar': None}

S = pd.Series(d)
print(S)
S['Wheat'] = 1000
print(S) 
S.index.name = "Food Type"
S.name = "Production - 2026"
print(S)

L = S.values
print(L)

print(S.size)
print(S.empty)
print(S.head(2))
print(S.tail(2))
