# Summary of Findings

**Problem:** How do salaries differ across employees, what drives them, and are departments within budget?

**Data:** Synthetic practice data for 1,470 employees (after cleaning 1,480 raw rows): department, city, gender, joining date, experience, rating and salary. Department budgets are made-up figures.

**Key insights**
1. Experience is strongly related to salary (correlation 0.91). Average salary is about 36,600 for 0-4 years and 80,000 for 15-19 years.
2. HR (105.9%) and Finance (104.2%) are over budget, while IT (90.5%) and Sales (92.2%) are under.
3. Rating shows almost no relationship with salary (correlation 0.00).

**Recommendations**
1. Review the HR and Finance budgets and salary costs before the next hiring or pay cycle.
2. Review the pay policy so that performance rating, not only experience, is considered.

**Limitations**
- The data and budgets are synthetic, so the results do not describe a real company.
- Correlation does not prove that experience causes higher pay.
- Missing values were filled and 8 salary outliers were capped, which affects averages and totals. Filled salaries show as a spike in the histogram and as flat rows in the scatter plot.
