import pandas as pd
import numpy as np

D = {2023: {'Rice': 100, 'Wheat': 400, 'Corn': 900, 'Jawar': 876}, 
     2024: {'Rice': 124, 'Wheat': 1400, 'Corn': 950, 'Jawar': 907},
     2025: {'Rice': 34, 'Wheat': 607, 'Corn': 902, 'Jawar': 444}}

df = pd.DataFrame(D)
print(df)