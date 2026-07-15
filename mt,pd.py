import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df=pd.read_csv("pokemon.csv")

type_count=df["Type1"].value_counts(ascending=True)
plt.barh(type_count.index,type_count.values,color="Red",edgecolor="Black")

plt.title("No of pokemon by Primary type")
plt.xlabel("Count")
plt.ylabel("Types")
plt.tight_layout()
plt.show()
