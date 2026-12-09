import matplotlib.pyplot as plt

produts = ['Rice','Wheat','Jawar','Ragi','Bajra']
production = [400,700,600,200,100]
exp = [0,0.3,0,0,0.2]

plt.pie(production, explode=exp, labels=produts, autopct="%.1f%%", radius=1.5, labeldistance=2)
plt.legend(loc = 2)
plt.show()