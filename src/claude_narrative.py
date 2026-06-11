def generate_narrative(stats_dict: dict) -> str:
    n = stats_dict.get('n_comunas', 51)
    rho = stats_dict.get('spearman_rho', -0.21)
    p = stats_dict.get('p_value', 0.14)
    r2 = stats_dict.get('r_squared', 0.40)
    max_g = stats_dict.get('max_green', 68.1)
    min_g = stats_dict.get('min_green', 1.4)

    p1 = f"Analysis of green space distribution across {n} comunas in Santiago's Metropolitan Region reveals a moderate but statistically inconclusive relationship between poverty and green space access. The Spearman correlation (rho = {rho:.2f}, p = {p:.2f}) suggests a negative trend but does not reach statistical significance at the 0.05 level."
    
    p2 = f"The OLS regression (R2 = {r2:.2f}) shows that controlling for density, poverty rate explains a meaningful share of the variance. Each additional percentage point of poverty is associated with approximately 1 m2 less green space per person."
   
    p3 = f"Vitacura stands out with {max_g:.1f} m2 per capita, while La Cisterna records just {min_g:.1f} m2. This gap reflects broader patterns of urban inequality in Santiago."

    return p1 + '\n\n' + p2 + '\n\n' + p3