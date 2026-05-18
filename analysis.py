import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

# Load XRD dataset
data = pd.read_csv("xrd_data.csv")

theta = data["TwoTheta_Intensity"]
intensity = data["Intensity"]

# Detect peaks
peaks, properties = find_peaks(intensity, height=1000)

# Plot XRD pattern
plt.figure(figsize=(8,5))
plt.plot(theta, intensity, label="XRD Pattern")

# Mark detected peaks
plt.plot(theta[peaks], intensity[peaks], "ro", label="Detected Peaks")

plt.xlabel("2θ (degrees)")
plt.ylabel("Intensity (a.u.)")
plt.title("Synthetic XRD Peak Analysis")
plt.legend()
plt.grid()

plt.show()

# Print peak positions
print("Detected Peak Positions:")
for p in peaks:
    print(f"2θ = {theta[p]}°")
