import numpy as np
import matplotlib.pyplot as plt
import os

# Model parameters
r = 0.000009
K = 1000
P0 = 50

# Time interval
t = np.linspace(0, 50, 500)

# Mathematical model
P = K / (1 + (K/P0 - 1)*np.exp(-r*t))

# Create output folders
os.makedirs("07-Figures", exist_ok=True)
os.makedirs("06-Simulations", exist_ok=True)

# Generate figure
plt.plot(t, P)
plt.xlabel("Time")
plt.ylabel("Population")
plt.title("Bacterial Population Growth")
plt.grid(True)
plt.savefig("07-Figures/population.png", dpi=300)
plt.close()

# Save numerical results
np.savetxt(
    "06-Simulations/population.csv",
    np.column_stack((t, P)),
    delimiter=",",
    header="Time,Population",
    comments=""
)
