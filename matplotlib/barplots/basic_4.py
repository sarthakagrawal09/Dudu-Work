import numpy as np
import matplotlib.pyplot as plt

x = ['Python','c','c++','Java']
y = [85,70,60,82]
z = [20,30,40,50]

width = 0.2
p = np.arange(len(x))
p1 = [j + width for j in p]

plt.xlabel('Language', fontsize = 15)
plt.ylabel('Number', fontsize = 15)

plt.title('PS-Softech', fontsize = 20)

plt.bar(p,y,width,color='r',label='popularity')
plt.bar(p1,z,width,color='y',label='popularity1')

plt.xticks(p+width/2,x,rotation=20)
plt.legend()
plt.show()