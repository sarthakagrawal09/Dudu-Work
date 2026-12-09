import pandas as pd

P2023 = [100,400,500]
P2024 = [600,100,800]
P2025 = [126,1789,804,900]

df = pd.DataFrame(P2023, index=['Rice','Wheat','Corn'], columns=['2023'])
print(df)

df = pd.DataFrame([P2023,P2024,P2025], index=[2023,2024,2025], columns=['Rice','Wheat','Jawar','Ragi'])
print(df)