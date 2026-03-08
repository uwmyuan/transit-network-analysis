# Example: Network Efficiency (Modules 02, 04, 12, 14)

This example covers calculating non-linearity, overlap (co-linear) coefficients, average stop spacing, and overall network density.

## Commands

### 1. Non-linearity Calculation (Module 02)
Compare actual route length with straight-line distance.
```bash
python .agents/skills/transit-network-analysis/scripts/network_analyzer.py \
    non-linearity \
    --dist data/straight_distances.xlsx \
    --length data/route_lengths.xlsx \
    --out results/non_linearity_results.xlsx
```

### 2. Route Overlap & Co-linearity (Module 04)
Identify line segments where too many routes share the same path.
```bash
python .../network_analyzer.py overlap \
    --folder data/route_geometries/ \
    --base "Main_St_Corridor" \
    --outdir results/overlap_analysis/
```

### 3. Average Stop Spacing (Module 12)
Calculate the mean distance between adjacent stops.
```bash
python .../network_analyzer.py stop-spacing \
    --stops data/stop_list.xlsx \
    --out results/stop_spacing.xlsx
```

### 4. Network Density (Module 14)
Evaluate centerline length per unit area.
```bash
python .../network_analyzer.py density \
    --network data/road_network.geojson \
    --area data/district_boundary.geojson \
    --out results/network_density.xlsx
```
