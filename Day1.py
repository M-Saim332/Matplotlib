import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

""" a=[1,2,3]
b=[5,19,7]
z=[20,9,18]
plt.plot(a,b)
plt.grid()
plt.show() """
#Using the Numpy array
""" x=np.array([2022,2023,2024,2025])
y=np.array([100,200,300,400])
plt.plot(x,y)
plt.grid()
plt.show() """
#Using the Customizations
x=np.array([2022,2023,2024,2025])
y=np.array([100,700,600,1000])
y1=np.array([20,300,1000,900])
y2=np.array([50,350,300,500])

plotstyle=dict(marker='o',markersize=8,linewidth=3,linestyle="solid",
               markerfacecolor="#2594f5",markeredgecolor="#2594f5")

plt.plot(x,y,**plotstyle,color="#0505ab") # **=Unpack dictionary
plt.plot(x,y1,**plotstyle,color="#e6900f") 
plt.plot(x,y2,**plotstyle,color="#54A51E") 

'''Using the labels,title and ticks'''
plt.title("Stocks Overview",fontsize=25,family="Arial"
          ,fontweight="bold")
plt.xlabel("Year",fontsize=20,family="Arial"
          ,fontweight="bold")
plt.ylabel("Price of Stocks",fontsize=20,family="Arial"
          ,fontweight="bold")
plt.xticks(x)

#plt.grid()
plt.grid(axis="y",linewidth=2,color='Lightgray',linestyle="dashed")
plt.show()