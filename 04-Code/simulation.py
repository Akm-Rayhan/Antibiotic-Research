import numpy as np
import matplotlib.pyplot as plt
import os

# Model parameters
r = 0.3
K = 1000
P0 = 50

# Time interval
t = np.linspace(0, 50, 500)

# Logistic growth model
P = K / (1 + (K/P0 - 1)*np.exp(-r*t))

# Generate figure
plt.plot(t, P)
plt.xlabel("Time")
plt.ylabel("Population")
plt.title("Bacterial Population Growth")
plt.grid(True)

# Save figure
os.makedirs("07-Figures", exist_ok=True)
plt.savefig("07-Figures/population.png", dpi=300)
plt.close()
