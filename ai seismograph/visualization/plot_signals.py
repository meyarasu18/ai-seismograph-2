import numpy as np
import matplotlib.pyplot as plt

# Simulated signal
t = np.linspace(0, 10, 500)
signal = np.sin(2 * np.pi * 5 * t)

plt.plot(t, signal)
plt.title("Seismic Signal Waveform")
plt.xlabel("Time")
plt.ylabel("Amplitude")

# Highlight event
plt.axvspan(2, 4, color='red', alpha=0.3)

plt.show()