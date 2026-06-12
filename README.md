# Verde Desigual: Green Space Inequality in Santiago, Chile

**Is green space distributed equitably across Santiago's comunas?**  
This project explores the relationship between poverty rates and green space access 
across 51 urban comunas in Chile's Metropolitan Region, using spatial analysis, 
statistical modelling, and interactive visualisations.

> **Note on scope:** The analysis covers 51 of the 52 urban comunas in the RM. 
> San Pedro (cod. 13505) was excluded because it does not appear in the Censo 2024 urban
> boundaries dataset as it is the only 100% rural comuna in the RM. The project scope is comunas
> with urban areas and San Pedro does not meet the criteria.

---

## Key Findings

- Spearman correlation between poverty and green space per capita: **rho = -0.21** (p = 0.14, not significant)
- The negative direction is consistent with the hypothesis, but the result is not statistically 
  significant at p < 0.05. The right-skewed distribution of green space per capita, where most comunas 
  cluster below 25 m² with a clear outlier at 68 m², makes Spearman more appropriate than Pearson here.
- OLS regression controlling for population density: **R² = 0.40**, poverty coefficient significant 
  at p < 0.001. The OLS detects a significant poverty effect that Spearman misses because controlling 
  for density isolates the poverty signal more clearly.
- Vitacura has **68 m² of green space per person**, over 45 times more than La Cisterna at 1.4 m²
- Outliers in both directions weaken the simple correlation: wealthy comunas like Vitacura and 
  Providencia confirm the expected pattern, but peripheral comunas such as Alhué (29.9 m², 
  poverty 23%) contradict it, likely due to low population relative to available green land.

### Limitations
- Green space is measured as total area per capita, not proximity or accessibility. 
  A large park on the edge of a comuna does not mean residents can easily reach it.
- 51 comunas is a small sample for detecting moderate correlations reliably.
- Poverty rate at the comunal level may mask within-comuna inequality.

---

## Data Sources

| Dataset | Source |
|---|---|
| Comunas boundaries | Censo 2024 - INE |
| Population | Censo 2024 - INE |
| Poverty rate | CASEN 2024 - Ministerio de Desarrollo Social |
| Green spaces | OpenStreetMap via osmnx |

---

## Project Structure

    portfolio-eda-santiago/
    ├── notebooks/
    │   ├── 01_ingest.ipynb       # Load and inspect raw data
    │   ├── 02_clean.ipynb        # Cleaning, filtering, spatial join
    │   ├── 03_analysis.ipynb     # Spearman, OLS, summary table, narrative
    │   └── 04_vis.ipynb          # Choropleth map and scatter plot
    ├── src/
    │   └── claude_narrative.py   # AI narrative generator (API-ready)
    ├── data/
    │   ├── raw/                  # Original source files
    │   └── interim/              # Cleaned datasets
    └── figures/                  # Saved chart images

---

## Visualisations

### Green Space per Capita by Comuna
![Choropleth](figures/choropleth_green_space.png)

### Green Space vs Poverty Rate
![Scatter](figures/scatter_poverty_green.png)

---

## How to Run Locally

```bash
git clone https://github.com/ruthsepulveda/portfolio-eda-santiago
cd portfolio-eda-santiago
pip install -r requirements.txt
jupyter lab
```

---

## Author

Ruth Sepúlveda - [GitHub](https://github.com/ruthsepulveda)  
Domain Data Scientist | Urban Planning and Environmental Systems
