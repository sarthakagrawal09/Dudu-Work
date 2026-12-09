import pandas as pd
import numpy as np

L = ['Physics', 'Chemistry', 'Maths']
D = {'Amit': pd.Series([78,76,90], index = L),
     'Pankaj': pd.Series([65,78,99], index = L),
     'Anuj': pd.Series([73,56,98], index = L)}

df = pd.DataFrame(D)
print(df)