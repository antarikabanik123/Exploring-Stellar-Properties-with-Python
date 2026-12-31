import matplotlib.pyplot as plt
import numpy as np
from stellar_properties import stellar_data


mass_data = stellar_data.dropna(
    subset=["st_mass", "luminosity"]
)

print("Stars with mass and luminosity:", len(mass_data))

plt.figure(figsize=(8, 5))

plt.hist(stellar_data["st_logg"].dropna(), bins=40)

plt.xlabel("Surface Gravity (log g)")
plt.ylabel("Number of Stars")
plt.title("Distribution of Stellar Surface Gravity")

plt.grid(True, alpha=0.3)
plt.show()

print(stellar_data["st_logg"].describe())

correlation = mass_data["st_mass"].corr(
    mass_data["luminosity"],
    method="pearson"
)

print("Mass-Luminosity correlation:", correlation)


main_sequence = mass_data[
    (mass_data["st_logg"] >= 4.0) &
    (mass_data["st_logg"] <= 5.0)
]

print("Main-sequence-like stars:", len(main_sequence))


correlation_ms = main_sequence["st_mass"].corr(
    main_sequence["luminosity"],
    method="pearson"
)

print("Main-sequence mass-luminosity correlation:", correlation_ms)


log_mass = np.log10(main_sequence["st_mass"])
log_luminosity = np.log10(main_sequence["luminosity"])

slope, intercept = np.polyfit(
    log_mass,
    log_luminosity,
    1
)

print("Mass-luminosity exponent:", slope)
print("Intercept:", intercept)


plt.figure(figsize=(8, 6))

plt.scatter(
    mass_data["st_mass"],
    mass_data["luminosity"],
    s=10,
    alpha=0.5
)

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Stellar Mass (M/M_sun)")
plt.ylabel("Luminosity (L/L_sun)")
plt.title("Stellar Mass–Luminosity Relation")

plt.grid(True, which="both", alpha=0.3)

plt.show()

correlation = mass_data["st_mass"].corr(
    mass_data["luminosity"],
    method="pearson"
)

print("Mass-Luminosity correlation:", correlation)


plt.figure(figsize=(8, 6))

plt.scatter(
    main_sequence["st_mass"],
    main_sequence["luminosity"],
    s=10,
    alpha=0.35,
    label="Main-sequence-like stars"
)

# Fitted relation
mass_fit = np.linspace(
    main_sequence["st_mass"].min(),
    main_sequence["st_mass"].max(),
    200
)

luminosity_fit = 10**intercept * mass_fit**slope

plt.plot(
    mass_fit,
    luminosity_fit,
    linewidth=2,
    label=f"Fit: L ∝ M^{slope:.2f}"
)

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Stellar Mass (M/M_sun)")
plt.ylabel("Luminosity (L/L_sun)")
plt.title("Mass–Luminosity Relation")

plt.grid(True, which="both", alpha=0.3)
plt.legend()

plt.show()