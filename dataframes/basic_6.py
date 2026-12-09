import pandas as pd

D = {'Eren': {'Physics': 78, 'Chemistry': 98, 'Maths': 66},
     'Levi': {'Physics': 90, 'Chemistry': 90, 'Maths': 67},
     'Mikasa': {'Physics': 78, 'Chemistry': 56, 'Maths': 78},
     'Gojo': {'Physics': 67, 'Chemistry': 89, 'Maths': 90},
     'Zenithsu': {'Physics': 91, 'Chemistry': 78, 'Maths': 89}}

df = pd.DataFrame(D)
print(df)

# add new data
df['Rengoku'] = [89,90,54]
print(df)


# change previous data
df['Zenithsu'] = [90,54,67]
print(df)


# change data to zero
df['Gojo'] = 0
print(df)
print("----------------------------------------------------------------------------")

# show one data but bekar hai always use iloc
T = df['Eren']
print(T)
T = df['Eren'][['Physics']]
print(T)
T = df['Eren'][['Physics','Maths']]
print(T)


# sabke marks saath aayenge loc se
T = df.loc['Chemistry']
print(T)

T = df.loc[['Maths','Physics']]
print(T)

T = df.loc[:]
print(T)

T = df.loc['Maths':'Chemistry']
print(T)


df.loc['Maths']=0
print(df)


df.loc['Hindi'] = [1,3,4,5,6]
print(df)

df.drop('Maths', axis = 0)
print(df)