import pandas as pd

d2024 = {'Rice': 300, 'Wheat': 700, 'Bajra': 800, 'Ragi': 900, 'Jawar': None}
P2024 = pd.Series(d2024)

d2025 = {'Rice': 1300, 'Wheat': 900, 'Bajra': 1800, 'Ragi': 100, 'Jawar': 400, 'Corn': 500}
P2025 = pd.Series(d2025)

# addition
S = P2024 + P2025
print(S)

T = P2024.add(P2025, fill_value=0)
print(T)


# subtraction
S = P2024 - P2025
print(S)

T = P2024.sub(P2025, fill_value=0)
print(T)


# multiplication
S = P2024*P2025
print(S)

T = P2024.mul(P2025, fill_value=0)
print(T)


# division
S = P2024/P2025
print(S)

T = P2024.div(P2025, fill_value=0)
print(T)