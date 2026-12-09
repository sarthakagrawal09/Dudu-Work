import matplotlib.pyplot as plt

produts = ['Rice','Wheat','Jawar','Ragi','Bajra']
production = [400,700,600,200,100]

plt.legend(loc=2)
plt.pie(production, labels=produts, textprops={"fontsize":15}, wedgeprops={"linewidth":5, "edgecolor":"Black"})
plt.show()


