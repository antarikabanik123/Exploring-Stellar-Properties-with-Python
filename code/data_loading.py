import pandas as pd

from config import DATA_FILE

data = pd.read_csv(DATA_FILE, comment="#")

print(data.head())

print("Shape:")
print(data.shape)

print("\nColumns:")
print(data.columns.tolist())
print("\nInformation:")
print(data.info())

print("Number of rows:", len(data))

print("\nMissing values:")
print(data[[
    "st_teff",
    "st_rad",
    "st_mass",
    "st_met",
    "st_logg",
    "sy_dist"
]].isna().sum())