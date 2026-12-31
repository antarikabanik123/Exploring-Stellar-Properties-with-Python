import matplotlib.pyplot as plt

from stellar_properties import stellar_data


print(stellar_data["st_met"].describe())


plt.figure(figsize=(8, 5))

plt.hist(
    stellar_data["st_met"].dropna(),
    bins=100
)

plt.axvline(
    0,
    linestyle="--",
    linewidth=2,
    label="Solar metallicity"
)

plt.xlabel("[Fe/H]")
plt.ylabel("Number of Stars")
plt.title("Metallicity Distribution of Exoplanet Host Stars")

plt.grid(True, alpha=0.3)
plt.legend()

plt.show()


metal_mass = stellar_data.dropna(
    subset=["st_mass", "st_met"]
)

print("Stars with mass and metallicity:", len(metal_mass))


plt.figure(figsize=(8, 6))

plt.scatter(
    metal_mass["st_mass"],
    metal_mass["st_met"],
    s=10,
    alpha=0.5
)

plt.xlabel("Stellar Mass (M/M_sun)")
plt.ylabel("[Fe/H]")
plt.title("Stellar Mass vs Metallicity")

plt.axhline(
    0,
    linestyle="--",
    linewidth=1.5,
    label="Solar metallicity"
)

plt.grid(True, alpha=0.3)
plt.legend()

plt.show()


correlation_met_mass = metal_mass["st_mass"].corr(
    metal_mass["st_met"],
    method="pearson"
)

print("Mass-Metallicity correlation:", correlation_met_mass)



metal_planets = stellar_data.dropna(
    subset=["st_met", "sy_pnum"]
)

print("Systems with metallicity and planet count:", len(metal_planets))


print(metal_planets["sy_pnum"].describe())
print(metal_planets["sy_pnum"].value_counts().sort_index())


metallicity_by_planets = (
    metal_planets
    .groupby("sy_pnum")["st_met"]
    .agg(["count", "mean", "median"])
)

print(metallicity_by_planets)


plt.figure(figsize=(9, 6))

metal_planets.boxplot(
    column="st_met",
    by="sy_pnum"
)

plt.axhline(
    0,
    linestyle="--",
    linewidth=1.5,
    label="Solar metallicity"
)

plt.xlabel("Number of Confirmed Planets")
plt.ylabel("[Fe/H]")
plt.title("Stellar Metallicity vs Number of Confirmed Planets")
plt.suptitle("")

plt.grid(True, alpha=0.3)
plt.legend()

plt.show()