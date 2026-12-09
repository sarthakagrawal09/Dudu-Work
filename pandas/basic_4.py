import pandas as pd

d = {'Rice': 300, 'Wheat': 700, 'Bajra': 800, 'Ragi': 900}

S = pd.Series(d)
print(S)
print(S.iloc[1])
print(S.iloc[1:3])