import matplotlib.pyplot as plt
import numpy as np

x=np.array([0,1,2,3,3,1,4,5,8,7])#no of hours studies
y=np.array([45,50,55,55,65,50,70,73,85,84]) #Results


x1=np.array([0,1,6,9,3,4,5,8,7])#no of hours studies
y1=np.array([55,54,70,90,52,63,70,89,87])



plt.scatter(x,y,color="Red",alpha=0.4,s=100,label="Class A")
plt.scatter(x1,y1,color="Blue",alpha=0.4,s=100,label="Class B")
plt.title("Result Comparsion")
plt.xlabel("Hours of Study")
plt.ylabel("Result")
plt.legend()
plt.show()
