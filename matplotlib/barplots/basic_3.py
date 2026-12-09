import matplotlib.pyplot as plt

x = ['Bajra', 'Jawar', 'Rice', 'Wheat', 'Ragi']
y = [4000,2000,1500,400,6000]
z = [2000,1000,400,900,4000]

plt.xlabel('Cereal', fontsize=20)
plt.ylabel('Production MT', fontsize=20)
plt.title('PS-Softech', fontsize=20)

plt.bar(x,y, color="y", width=0.4)
plt.bar(x,z, color="r", width=0.4)

plt.show()