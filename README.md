# Exploring Stellar Properties with Python

A computational astronomy project using real exoplanet-host star data from the **NASA Exoplanet Archive** to investigate stellar temperatures, luminosities, masses, metallicities, surface gravities, planetary multiplicity, distances, and observational trends.

The project combines **Python-based data analysis, visualization, statistical analysis, and basic stellar astrophysics** to explore physical relationships within a real astronomical dataset.

---

## Project Overview

Understanding the physical properties of stars is fundamental to studying planetary systems and stellar populations.

In this project, I use a publicly available catalogue from the NASA Exoplanet Archive to investigate questions such as:

- How are stellar luminosities distributed?
- How do temperature and luminosity define the Hertzsprung–Russell diagram?
- How does stellar luminosity depend on stellar mass?
- Does the mass–luminosity relation become clearer when selecting main-sequence-like stars?
- What does the metallicity distribution of exoplanet host stars look like?
- Is there a relationship between stellar mass and metallicity?
- Does stellar metallicity vary systematically with the number of confirmed planets?
- How does apparent magnitude change with distance?

The project is designed as an introduction to **real astronomical data analysis**, moving from data cleaning and exploration toward physically motivated statistical analysis.

---

# Scientific Motivation

Stars are characterized by several interconnected physical properties.

Their effective temperature, radius, mass, luminosity, surface gravity, and chemical composition provide information about their physical state and evolutionary stage.

For example, stellar luminosity is related to radius and effective temperature through the Stefan–Boltzmann law. Stellar mass and luminosity are also strongly related for main-sequence stars.

By combining these physical relationships with observational data, it is possible to use computational methods to investigate whether theoretical expectations are visible in a real astronomical catalogue.

---

# Dataset

The dataset used in this project was obtained from the:

**NASA Exoplanet Archive — Planetary Systems Composite Parameters**

The downloaded catalogue was:

`PSCompPars_2026.12.29_18.24.20.csv`

The dataset was downloaded on **29 December 2026**.

The original catalogue contains:

- **6488 rows**
- **84 columns**

The dataset contains planetary-system and host-star parameters, including:

| Parameter | Meaning |
|---|---|
| `st_teff` | Stellar effective temperature (K) |
| `st_rad` | Stellar radius (solar radii) |
| `st_mass` | Stellar mass (solar masses) |
| `st_met` | Stellar metallicity, generally represented by [Fe/H] |
| `st_logg` | Surface gravity, log(g) |
| `sy_dist` | Distance to the planetary system (pc) |
| `sy_vmag` | Apparent visual magnitude |
| `sy_pnum` | Number of confirmed planets in the system |

The dataset also contains additional planetary and stellar parameters.

---

# Tools and Technologies

The project was developed in Python using:

- **Python**
- **NumPy**
- **Pandas**
- **Matplotlib**

Main techniques used:

- Data loading
- Missing-value analysis
- Data cleaning
- Statistical summaries
- Correlation analysis
- Logarithmic transformations
- Power-law fitting
- Scientific visualization
- Astronomical interpretation

---

# Project Structure

```text
Exploring-Stellar-Properties-with-Python/
│
├── README.md
│
├── code/
│   ├── config.py
│   ├── data_loading.py
│   ├── stellar_properties.py
│   ├── luminosity_analysis.py
│   ├── hr_diagram.py
│   ├── mass_luminosity_analysis.py
│   ├── metallicity_analysis.py
│   └── distance_analysis.py
│
├── data/
│   └── PSCompPars_2026.12.29_18.24.20.csv
│
├── figures/
│   ├── luminosity_distribution.png
│   ├── HR_diagram.png
│   ├── mass_luminosity.png
│   ├── mass_luminosity_fit.png
│   ├── metallicity_distribution.png
│   ├── mass_vs_metallicity.png
│   ├── metallicity_vs_planet_number.png
│   ├── distance_distribution.png
│   └── App_mag_vs_distance.png
│
├── results/
│   └── results.txt
│
└── requirements.txt
```

---

# 1. Data Loading and Initial Inspection

The first step was to load the NASA Exoplanet Archive catalogue using Pandas.

The downloaded file contains metadata lines beginning with `#`, so these lines were excluded during loading.

The resulting DataFrame contains:

```text
6488 rows × 84 columns
```

The dataset was then inspected to identify the stellar parameters required for the analysis.

---

# 2. Data Cleaning

Astronomical catalogues often contain missing measurements.

For the main stellar analysis, the following parameters were examined:

- Effective temperature
- Stellar radius
- Stellar mass
- Metallicity
- Surface gravity
- Distance

The original dataset contained the following missing values:

| Parameter | Missing values |
|---|---:|
| `st_teff` | 311 |
| `st_rad` | 336 |
| `st_mass` | 12 |
| `st_met` | 708 |
| `st_logg` | 344 |
| `sy_dist` | 28 |

For luminosity-related analysis, rows without both stellar temperature and radius were removed.

This reduced the main sample from:

```text
6488 → 6149 systems
```

---

# 3. Stellar Luminosity

The NASA catalogue does not directly provide the stellar luminosity used in this analysis.

Therefore, luminosity was calculated from stellar radius and effective temperature using the Stefan–Boltzmann relation.

In solar units:

```math
\frac{L}{L_\odot}
=
\left(\frac{R}{R_\odot}\right)^2
\left(\frac{T_{\mathrm{eff}}}{T_\odot}\right)^4
```

where:

```math
T_\odot = 5772\ \mathrm{K}
```

The `st_rad` column is already expressed in solar-radius units, so the calculation can be performed directly using the catalogue values.

The resulting quantity is:

```text
luminosity = L / L_sun
```

---

## Luminosity Distribution

The calculated luminosities have the following statistics:

| Statistic | Luminosity (L/L_sun) |
|---|---:|
| Count | 6149 |
| Mean | 6.7317 |
| Median | 0.8344 |
| Minimum | 8.16 × 10⁻⁷ |
| Maximum | 6264.84 |

The large difference between the mean and median shows that the distribution is strongly right-skewed.

Most systems have luminosities around the solar range, while a smaller number of highly luminous stars produce a long upper tail.

Because luminosity spans several orders of magnitude, a logarithmic x-axis was used for visualization.

![Stellar Luminosity Distribution](figures/luminosity_distribution.png)

---

# 4. Hertzsprung–Russell Diagram

The Hertzsprung–Russell (H–R) diagram is one of the most important tools in stellar astrophysics.

It relates stellar luminosity to effective temperature.

For this project, the diagram was constructed using:

- X-axis → effective temperature
- Y-axis → luminosity

Both axes were plotted logarithmically.

The temperature axis was inverted so that hotter stars appear toward the left, following the conventional H–R diagram orientation.

A temperature-based colour gradient was also added to make the temperature distribution easier to visualize.

The Sun was included as a reference point at approximately:

```text
T_eff = 5772 K
L/L_sun = 1
```

![Hertzsprung–Russell Diagram](figures/HR_diagram.png)

### Interpretation

The diagram shows several important stellar populations.

The main-sequence region contains stars following the general trend from hot, luminous stars to cooler, less luminous stars.

There are also stars that are relatively cool but highly luminous. These objects can have large radii, allowing them to remain luminous even at lower effective temperatures.

The distribution should not be interpreted as an unbiased representation of all stars because this dataset is specifically associated with **known exoplanetary systems**.

---

# 5. Stellar Mass Distribution

Stellar masses were examined using the `st_mass` parameter.

The available measurements give:

| Statistic | Mass (M/M_sun) |
|---|---:|
| Count | 6141 |
| Mean | 0.9569 |
| Median | 0.9500 |
| Minimum | 0.0147 |
| Maximum | 9.10 |

The mean and median are relatively close, indicating that the central part of the sample is concentrated around approximately one solar mass.

The very low minimum mass should be treated carefully because objects at the low-mass boundary may not represent ordinary main-sequence stars.

---

# 6. Mass–Luminosity Relation

One of the most important empirical relationships for main-sequence stars is the mass–luminosity relation.

For main-sequence stars, luminosity approximately follows a power law with stellar mass:

```math
L \propto M^\alpha
```

where the exponent depends on the mass range being considered.

A scatter plot of stellar mass against calculated luminosity was first produced for the full sample.

![Mass Luminosity Relation](figures/mass_luminosity.png)

The Pearson correlation coefficient for the full sample was:

```text
r = 0.4339
```

This indicates a moderate positive linear correlation, but the relation is considerably broadened.

One important reason is that the full sample contains stars at different evolutionary stages. The classical mass–luminosity relation is most appropriate for main-sequence stars.

---

# 7. Main-Sequence-Like Sample

To investigate this further, surface gravity was used as an approximate indicator of evolutionary state.

Surface gravity is related to stellar mass and radius and can be expressed as:

```math
g = \frac{GM}{R^2}
```

The catalogue provides `st_logg`, which represents the logarithm of surface gravity in cgs units.

A rough main-sequence-like selection was made using:

```text
4.0 ≤ log(g) ≤ 5.0
```

This produced:

```text
5584 main-sequence-like stars
```

The mass–luminosity correlation for this sample increased to:

```text
r = 0.6570
```

This stronger correlation supports the idea that including evolved stars in the original sample was broadening the mass–luminosity relation.

---

# 8. Power-Law Fit

The mass–luminosity relation was fitted in logarithmic space.

The fitted relation was:

```math
\log_{10}(L)
=
\alpha\log_{10}(M)+b
```

The fitted parameters were:

```text
Exponent α = 3.8798
Intercept b = -0.0166
```

Therefore, approximately:

```math
\frac{L}{L_\odot}
\approx
0.96
\left(\frac{M}{M_\odot}\right)^{3.88}
```

The fitted exponent is within the familiar approximate range expected for a main-sequence mass–luminosity relation.

![Mass Luminosity Fit](figures/mass_luminosity_fit.png)

### Scientific interpretation

The analysis demonstrates an important point:

**The mass–luminosity relation becomes clearer when the stellar sample is restricted to stars with properties consistent with the main sequence.**

This is an example of how physical understanding can be used to improve astronomical data analysis.

---

# 9. Stellar Metallicity

In astronomy, elements heavier than hydrogen and helium are collectively referred to as metals.

The `st_met` parameter represents stellar metallicity, generally expressed through the logarithmic `[Fe/H]` scale.

The definition is:

```math
[\mathrm{Fe/H}]
=
\log_{10}
\left(
\frac{(\mathrm{Fe/H})_{\mathrm{star}}}
{(\mathrm{Fe/H})_{\odot}}
\right)
```

Therefore:

```text
[Fe/H] = 0
```

means that the stellar iron-to-hydrogen abundance ratio is equal to the solar reference ratio.

Positive values indicate a higher ratio than the Sun, while negative values indicate a lower ratio.

For example:

```text
[Fe/H] > 0  → more metal-rich than the Sun
[Fe/H] = 0  → approximately solar metallicity
[Fe/H] < 0  → more metal-poor than the Sun
```

---

# 10. Metallicity Distribution

The metallicity measurements give:

| Statistic | [Fe/H] |
|---|---:|
| Count | 5773 |
| Mean | +0.0172 |
| Median | +0.0200 |
| Standard deviation | 0.1882 |
| Minimum | −1.00 |
| Maximum | +0.79 |

The distribution is centred close to solar metallicity.

![Metallicity Distribution](figures/metallicity_distribution.png)

The vertical reference line at `[Fe/H] = 0` represents solar metallicity.

### Interpretation

Most of the host stars in this sample have metallicities relatively close to the solar value, although the catalogue includes both metal-poor and metal-rich systems.

This distribution should be interpreted in the context of an **exoplanet-host sample**, rather than as a representative metallicity distribution of the entire Milky Way stellar population.

---

# 11. Stellar Mass vs Metallicity

The relationship between stellar mass and metallicity was also investigated.

![Mass vs Metallicity](figures/mass_vs_metallicity.png)

The Pearson correlation coefficient was:

```text
r = 0.1746
```

This represents a weak positive linear correlation.

The plot does not show a strong linear relationship between stellar mass and metallicity.

### Interpretation

The weak correlation indicates that present-day stellar mass alone does not strongly determine the metallicity measured for the stars in this catalogue.

Metallicity is more directly related to the chemical environment and evolutionary history of a star-forming region than to simply the current stellar mass.

This analysis is descriptive and should not be interpreted as evidence of a causal relationship.

---

# 12. Planetary Multiplicity

The number of confirmed planets in each system was investigated using `sy_pnum`.

The distribution was:

| Number of planets | Number of systems |
|---:|---:|
| 1 | 3194 |
| 2 | 1373 |
| 3 | 657 |
| 4 | 320 |
| 5 | 135 |
| 6 | 72 |
| 7 | 14 |
| 8 | 8 |

The mean number of confirmed planets was:

```text
1.8119
```

and the median was:

```text
1
```

The dataset is therefore strongly dominated by systems with one confirmed planet.

---

# 13. Metallicity vs Number of Planets

The next question was whether stellar metallicity changes systematically with the number of confirmed planets.

The mean and median metallicities were calculated for each planetary multiplicity group.

| Planets | Mean [Fe/H] | Median [Fe/H] |
|---:|---:|---:|
| 1 | +0.0216 | +0.020 |
| 2 | +0.0290 | +0.030 |
| 3 | −0.0078 | 0.000 |
| 4 | −0.0081 | +0.020 |
| 5 | −0.0307 | −0.010 |
| 6 | +0.0048 | +0.060 |
| 7 | +0.1853 | +0.106 |
| 8 | −0.0420 | −0.120 |

![Metallicity vs Planet Number](figures/metallicity_vs_planet_number.png)

### Interpretation

There is no obvious monotonic trend in stellar metallicity with the number of confirmed planets.

The one- through six-planet groups have mean metallicities relatively close to solar.

The seven- and eight-planet groups contain very few systems:

```text
7 planets → 14 systems
8 planets → 8 systems
```

Therefore, their mean and median metallicities should not be interpreted as strong evidence for a population-level trend.

This analysis demonstrates the importance of considering **sample size** when interpreting astronomical correlations.

---

# 14. Distance Distribution

The distance to each planetary system was investigated using `sy_dist`.

The available measurements give:

| Statistic | Distance (pc) |
|---|---:|
| Count | 6131 |
| Mean | 471.86 |
| Standard deviation | 467.24 |
| Minimum | 1.30 |
| 25th percentile | 91.31 |
| Median | 324.41 |
| 75th percentile | 746.93 |
| Maximum | 4330 |

The nearest systems in the sample are approximately 1.3 pc away, while the most distant systems extend to about 4330 pc.

The median distance is approximately 324 pc.

![Distance Distribution](figures/distance_distribution.png)

### Interpretation

The mean distance is larger than the median, indicating a right-skewed distribution with a substantial distant tail.

A logarithmic x-axis is useful because the systems span a very large range in distance.

---

# 15. Apparent Magnitude vs Distance

The apparent visual magnitude `sy_vmag` was compared with distance.

Apparent magnitude describes how bright an object appears from Earth.

A larger magnitude corresponds to a fainter apparent source.

The analysis used:

```text
6119 systems
```

with both distance and apparent magnitude available.

![Apparent Magnitude vs Distance](figures/App_mag_vs_distance.png)

### Interpretation

A general upward trend is visible:

**As distance increases, stars generally appear fainter.**

However, the relationship is not a single straight line because stars have different intrinsic luminosities.

A luminous star can appear relatively bright even at a large distance, while a less luminous star can appear faint at a smaller distance.

The non-uniform distribution also illustrates the effects of observational selection and survey sensitivity.

The observed pattern should therefore not be interpreted simply as a universal distance–magnitude law.

---

# 16. Summary of Main Results

The main results of the project are:

### Dataset

```text
Original systems: 6488
Systems with temperature and radius: 6149
```

### Stellar luminosity

```text
Median luminosity ≈ 0.834 L_sun
Mean luminosity ≈ 6.732 L_sun
```

The large difference between mean and median indicates a strongly skewed luminosity distribution.

### H–R diagram

The temperature–luminosity distribution reproduces the broad structure expected from different stellar populations and evolutionary states.

### Mass–luminosity relation

Full sample:

```text
Pearson r = 0.4339
```

Main-sequence-like sample:

```text
Pearson r = 0.6570
```

Power-law fit:

```text
L ∝ M^3.88
```

### Metallicity

```text
Mean [Fe/H]   = +0.017
Median [Fe/H] = +0.020
```

The sample is centred close to solar metallicity.

### Mass–metallicity relation

```text
Pearson r = 0.1746
```

This indicates only a weak positive linear correlation.

### Planetary multiplicity

Most systems contain one confirmed planet.

```text
1-planet systems = 3194
2-planet systems = 1373
```

There is no obvious monotonic metallicity trend with the number of confirmed planets.

### Distance

```text
Median distance ≈ 324 pc
Maximum distance = 4330 pc
```

### Distance–magnitude relation

More distant systems generally appear fainter, while the scatter reflects differences in intrinsic stellar luminosity and observational selection.

---

# 17. Scientific Discussion

This project demonstrates how relatively simple computational techniques can be used to extract physically meaningful information from a real astronomical catalogue.

Several important results emerged.

First, the calculated luminosity distribution is strongly skewed. This makes logarithmic visualization essential when dealing with stellar properties spanning several orders of magnitude.

Second, the H–R diagram demonstrates how temperature and luminosity can be combined to investigate stellar populations and evolutionary states.

Third, the mass–luminosity analysis illustrates the importance of **sample selection**. The correlation becomes stronger after selecting stars with surface gravities characteristic of a main-sequence-like population.

The fitted exponent of approximately 3.88 is also consistent with the general expectation that main-sequence luminosity increases strongly with stellar mass.

The metallicity analysis shows that the exoplanet-host sample is concentrated relatively close to solar metallicity. However, the weak mass–metallicity correlation indicates that stellar mass alone does not provide a strong explanation for metallicity differences within this dataset.

Finally, the distance and apparent-magnitude analysis provides a simple demonstration of observational effects. Astronomical catalogues are not necessarily unbiased samples of the underlying stellar population.

---

# 18. Limitations

Several limitations should be considered when interpreting these results.

### 1. Exoplanet-host selection

The dataset is not a random sample of all stars.

It contains systems associated with known or confirmed exoplanets, so the observed distributions may differ from those of the general stellar population.

### 2. Missing data

Not every system has measurements for every stellar parameter.

Different analyses therefore use slightly different sample sizes.

### 3. Main-sequence selection

The condition:

```text
4.0 ≤ log(g) ≤ 5.0
```

was used as a practical main-sequence-like selection rather than a complete stellar-classification procedure.

### 4. Low-number planetary systems

The groups containing seven and eight confirmed planets contain very few systems, making their metallicity statistics uncertain.

### 5. Calculated luminosity

Luminosity was derived from catalogue temperature and radius measurements rather than directly measured.

Consequently, uncertainties in those parameters propagate into the calculated luminosity.

### 6. Correlation does not imply causation

The correlation analyses describe statistical associations within the catalogue.

They do not establish physical causation.

---

# 19. Future Improvements

This project can be extended in several directions.

Possible improvements include:

- Propagating uncertainties in temperature and radius into luminosity.
- Using stellar radius and mass to calculate surface gravity independently.
- Separating main-sequence stars from evolved stars more rigorously.
- Investigating stellar spectral types.
- Comparing metallicity with planetary properties such as planet mass and radius.
- Investigating hot-Jupiter occurrence as a function of metallicity.
- Comparing different planetary-system architectures.
- Using Gaia astrometric parameters for more detailed stellar-population analysis.
- Performing multivariable statistical analysis.
- Exploring stellar kinematics and Galactic populations.
- Applying the analysis to larger stellar catalogues.

These extensions provide a natural transition toward more advanced computational astrophysics and astronomical data-analysis projects.

---

# 20. Conclusion

This project used real astronomical data from the NASA Exoplanet Archive to investigate several fundamental stellar properties and their relationships.

Starting from raw catalogue data, the workflow included:

```text
Data loading
      ↓
Data inspection
      ↓
Missing-value analysis
      ↓
Data cleaning
      ↓
Physical calculations
      ↓
Statistical analysis
      ↓
Scientific visualization
      ↓
Physical interpretation
```

The analysis reproduced several expected astrophysical trends, including the broad structure of the H–R diagram, the positive mass–luminosity relation for main-sequence-like stars, and the general increase of apparent faintness with distance.

The project also demonstrates an important aspect of astronomical data analysis: **real observational datasets contain selection effects, missing measurements, heterogeneous populations, and statistical limitations that must be considered when interpreting results.**

---

# 21. Reproducibility

The analysis scripts are provided in the `code/` directory.

The required Python packages are listed in:

```text
requirements.txt
```

To install the dependencies:

```bash
pip install -r requirements.txt
```

The dataset should be downloaded from the NASA Exoplanet Archive and placed in the appropriate `data/` directory.

The analysis scripts can then be executed individually to reproduce the corresponding calculations and figures.

---

# 22. Acknowledgements

This project uses data from the **NASA Exoplanet Archive**, operated by the California Institute of Technology under contract with NASA.

Dataset:

**NASA Exoplanet Archive — Planetary Systems Composite Parameters**

The analysis and visualizations in this repository were independently developed in Python.

---

# 23. Author

**Antarika Banik**

Computational Physics | Astronomy | Scientific Data Analysis

Interests include:

- Computational astrophysics
- Astronomical data analysis
- Stellar physics
- Spectroscopy
- Numerical methods
- Observational astronomy
- Scientific programming with Python
