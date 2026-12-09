import pandas as pd

d = {'Rice': 300, 'Wheat': 700, 'Bajra': 800, 'Ragi': 900, 'Jawar': None}
S = pd.Series(d)
print(S)

print(S.count())
print(S.size)