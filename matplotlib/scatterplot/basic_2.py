import matplotlib.pyplot as plt

day = [1,2,3,4,5,6,7]
no = [2,3,1,4,3,5,6]

colors = ['r','y','g','b','r','g','r']
sizes = [400,200,400,300,200,100,600]

plt.scatter(day,no,c=colors,s=sizes)
plt.title('Scatter plot', fontsize = 25)

plt.xlabel('Day', fontsize = 20)
plt.ylabel('No', fontsize = 15)

plt.show()