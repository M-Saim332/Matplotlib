import numpy as np
import matplotlib.pyplot as plt

#A subplot allows you to display multiple graphs in the same figure (window).
#Figure=Entire Canvas
#Ax=Single plot (numpy array)

import numpy as np
import matplotlib.pyplot as plt

# Create x values
x = np.arange(1, 11)

# Create a 2x2 grid of subplots
fig, axes = plt.subplots(2, 2, figsize=(8, 6))

# Graph 1: x
axes[0, 0].plot(x, x, color="red")
axes[0, 0].set_title("x")

# Graph 2: x²
axes[0, 1].plot(x, x**2, color="blue")
axes[0, 1].set_title("x²")

# Graph 3: x³
axes[1, 0].plot(x, x**3, color="green")
axes[1, 0].set_title("x³")

# Graph 4: x⁴
axes[1, 1].plot(x, x**4, color="purple")
axes[1, 1].set_title("x⁴")

# Adjust spacing
plt.tight_layout()

# Display the figure
plt.show()