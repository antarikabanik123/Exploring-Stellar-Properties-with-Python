import pandas as pd

from config import DATA_FILE

data = pd.read_csv(DATA_FILE, comment="#")
stellar_data = data.dropna(
    subset=["st_teff", "st_rad"]
).copy()

T_sun = 5772
stellar_data["luminosity"] = (
    stellar_data["st_rad"]**2
    * (stellar_data["st_teff"] / T_sun)**4
)

luminosity = stellar_data["luminosity"]
