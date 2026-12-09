import pandas as pd
import numpy as np

# A = pd.Series([100,300,500,700], index = ['Rice', 'Wheat', 'Jawar', 'Corn'])
# D = pd.DataFrame(A, columns = [2023])
# print(D)

Y2023 = pd.Series([100,200,300,400], index = ['Rice', 'Wheat', 'Jawar', 'Corn']) 
Y2024 = pd.Series([123,321,320,999], index = ['Rice', 'Wheat', 'Jawar', 'Corn'])
Y2025 = pd.Series([450,212,760,990], index = ['Rice', 'Wheat', 'Jawar', 'Corn'])

D = pd.DataFrame([Y2023,Y2024,Y2025], index = [2023,2024,2025])
print(D)