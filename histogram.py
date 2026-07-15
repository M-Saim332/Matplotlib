import numpy as np 
import matplotlib.pyplot as plt

scores=np.random.normal(loc=80,scale=10,size=100)

scores=np.clip(scores,0,100)

plt.hist(scores,bins=10,color="Yellow",edgecolor="Black")
plt.title("Exam Scores")
plt.xlabel("Score")
plt.ylabel("No of Students")
plt.show()