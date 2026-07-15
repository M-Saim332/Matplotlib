import numpy as np 
import matplotlib.pyplot as plt

categories=np.array(["Grains","Fruits","Dairy","Protein","Vegetables","Sweets"])
values=np.array([10,4,5,6,2,1])

#plt.bar(categories,values)#Vertical Barchart

plt.barh(categories,values)# Horizontal BarChart
plt.grid(axis="y") #We can make the customixation also we did in the last lecture
plt.show()