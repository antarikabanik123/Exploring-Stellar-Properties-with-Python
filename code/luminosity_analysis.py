import numpy as np
import matplotlib.pyplot as plt

from stellar_properties import (
    data,
    luminosity,
    stellar_data,
)

print("Original rows:", len(data))
print("Rows with temperature and radius:", len(stellar_data))
print(stellar_data[["st_teff", "st_rad"]].head())

print(stellar_data[["st_teff", "st_rad", "luminosity"]].head())

print(stellar_data["luminosity"].describe())

bins = np.logspace(
    np.log10(luminosity.min()),
    np.log10(luminosity.max()),
    50
)

plt.figure(figsize=(8, 5))

plt.hist(luminosity, bins=bins)

plt.xscale("log")

plt.xlabel("Luminosity (L/L_sun)")
plt.ylabel("Number of stars")
plt.title("Distribution of Stellar Luminosities")

plt.grid(True, which="both")
plt.show()