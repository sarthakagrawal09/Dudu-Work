import matplotlib.pyplot as plt

produts = ['Rice','Wheat','Jawar','Ragi','Bajra']
production = [400,700,600,200,100]

plt.pie(production, labels=produts, autopct="%.1f%%", wedgeprops={"linewidth":2, "edgecolor":"Black"})
plt.legend(loc="upper right", bbox_to_anchor=(1,0,0.3,1))
plt.show()