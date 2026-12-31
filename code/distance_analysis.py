import matplotlib.pyplot as plt
import numpy as np

from stellar_properties import stellar_data


print(stellar_data["sy_dist"].describe())

distance = stellar_data["sy_dist"].dropna()

bins = np.logspace(
    np.log10(distance.min()),
    np.log10(distance.max()),
    100
)

plt.figure(figsize=(8, 5))

plt.hist(
    distance,
    bins=bins
)

plt.xscale("log")

plt.xlabel("Distance (pc)")
plt.ylabel("Number of Systems")
plt.title("Distribution of Exoplanet Host-System Distances")
plt.grid(True, which="both", alpha=0.3)

plt.show()

brightness_data = stellar_data.dropna(
    subset=["sy_dist", "sy_vmag"]
)

print("Systems with distance and apparent magnitude:", len(brightness_data))

plt.figure(figsize=(8, 6))

plt.scatter(
    brightness_data["sy_dist"],
    brightness_data["sy_vmag"],
    s=10,
    alpha=0.5
)

plt.xscale("log")

plt.xlabel("Distance (pc)")
plt.ylabel("Apparent Magnitude (V)")
plt.title("Apparent Magnitude vs Distance")

plt.grid(True, which="both", alpha=0.3)

plt.show()