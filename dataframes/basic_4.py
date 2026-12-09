import pandas as pd
import numpy as np

D = {'Rice': {'2023': 100, '2024': 400, '2025': 900}, 
     'Wheat': {'2023': 124, '2024': 1400, '2025': 950},
     'Corn': {'2023': 34, '2024': 607, '2025': 902}}

df = pd.DataFrame(D, columns = ['Wheat', 'Rice', 'Corn']) 
print(df)