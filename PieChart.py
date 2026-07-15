import numpy as np 
import matplotlib.pyplot as plt

categories=np.array(["Freshmen","Sophomores","Juniors","Seniors"])
values=np.array([400,300,200,220])
color=np.array(["Red","Blue","Orange","Yellow"])
plt.pie(values,labels=categories,
        colors=color,autopct="%1.1f%%",shadow=True,
        explode=[0,0,0,0.2],startangle=90)
plt.title("My College")
plt.show()