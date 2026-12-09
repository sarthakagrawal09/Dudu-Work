import pandas as pd

D = {'Eren': {'Physics': 78, 'Chemistry': 98, 'Maths': 66},
     'Levi': {'Physics': 90, 'Chemistry': 90, 'Maths': 67},
     'Mikasa': {'Physics': 78, 'Chemistry': 56, 'Maths': 78},
     'Gojo': {'Physics': 67, 'Chemistry': 89, 'Maths': 90},
     'Zenithsu': {'Physics': 91, 'Chemistry': 78, 'Maths': 89}}

df = pd.DataFrame(D)
print(df)
 
k = df.rename({'Maths':'M', 'Physics':'P'}, axis = 'index')
print(k)

j = df.rename({'Eren':'Tanjiro', 'Mikasa':'Mitsuri'}, axis='columns')
print(j)