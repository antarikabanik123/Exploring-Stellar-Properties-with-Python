import matplotlib.pyplot as plt

from stellar_properties import (
    luminosity,
    stellar_data,
)

plt.figure(figsize=(9, 6))

scatter = plt.scatter(
    stellar_data["st_teff"],
    luminosity,
    c=stellar_data["st_teff"],
    cmap="plasma",
    s=10,
    alpha=0.6
)

plt.xscale("log")
plt.yscale("log")

plt.gca().invert_xaxis()

plt.xlabel("Effective Temperature (K)")
plt.ylabel("Luminosity (L/L_sun)")
plt.title("Hertzsprung–Russell Diagram")

cbar = plt.colorbar(scatter)
cbar.set_label("Effective Temperature (K)")

plt.scatter(
    5772,
    1,
    s=100,
    marker="*",
    edgecolor="white",
    label="Sun"
)

plt.legend()

plt.grid(True, which="both", alpha=0.3)

plt.show()