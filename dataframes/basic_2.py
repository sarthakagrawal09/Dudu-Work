import pandas as pd
import numpy as np

D = [{'Rice':100, 'Wheat': 400, 'Corn': 900, 'Jawar': 876}, {'Rice': 124, 'Wheat': 1400, 'Corn': 950, 'Jawar': 444}]
df = pd.DataFrame(D, index=[2023,2024,2025])
print(df)
