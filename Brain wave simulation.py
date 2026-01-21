import numpy as np
import matplotlib.pyplot as plt

# Time axis
t = np.linspace(0, 1, 1000)

# Alpha wave frequency (10 Hz)
alpha_wave = np.sin(2 * np.pi * 10 * t)

plt.plot(t, alpha_wave)
plt.title("Simulated Alpha Brain Wave (10 Hz)")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.show()