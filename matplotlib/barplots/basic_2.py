import matplotlib.pyplot as plt

product = ['Pepsi', 'Fanta', 'Coke', 'Real']
Rang = ['Red', 'Green', 'Blue', 'Pink']
sale = [40000,30000,25000,50000]

plt.xlabel('Drinks', fontsize=15)
plt.ylabel('Sales', fontsize=15)

plt.title("Sale in Gwalior-2026", fontsize=20)

plt.bar(product,sale, color = Rang, width=0.5)
 
plt.show()