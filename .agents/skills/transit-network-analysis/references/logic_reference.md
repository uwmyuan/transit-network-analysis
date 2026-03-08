# Calculation Logic & Methodology Reference

This document details the mathematical normalization and logic rules used in the transit network analysis skill.

## 1. Indicator Normalization (Standardization)

To calculate a composite "Health Index", indicators must be normalized to a [0, 1] range. The following formulas are applied based on indicator properties:

### A. Positive Indicators (越大越优)
Example:日均客流量, 站点覆盖率
$$ \mu_{jk} = \frac{x_{jk}}{x_{j(max)} + x_{j(min)}} $$

### B. Negative Indicators (越小越优)
Example: 非直线系数, 重复客流, 换乘距离
$$ \mu_{jk} = \frac{x_{j(max)} + x_{j(min)} - x_{jk}}{x_{j(max)} + x_{j(min)}} $$

### C. Neutral / Target Indicators (越靠近某个值越好)
Example: 供需匹配度 (Target = 1.0), 班次占比
1. Calculate absolute deviation: $ \overline{x_{jk}} = |x_{jk} - target| $
2. Apply **Negative Indicator** formula to $ \overline{x_{jk}} $.

---

## 2. Transfer-Competition (競合) Identification Rules

When comparing Bus and Rail ODs to identify "Repeated vs. Cooperative" flow, the following Space-Time rules apply:

### Double-Dimension Transfer Rule
An OD pair is considered **Cooperative (Transfer)** rather than **Competitive (Repeated)** if:
1. **Temporal**: The gap between bus swiping and rail entry is within a specific threshold (e.g., 30-60 mins).
2. **Spatial**: The bus alighting station and rail entry station are "Repeated Stops" or within walking distance (≤ 200m).

---

## 3. Route Health Index (AHP Logic)

The skill uses the **Analytic Hierarchy Process (AHP)** logic for scoring:
1. **Pairwise Comparison Matrix**: Constructed based on the standard deviation of indicators to determine weights.
2. **Consistency Check**: Consistency Ratio ($CR$) must be < 0.1.
3. **Composite Score**: Sum of normalized indicators multiplied by weights.
