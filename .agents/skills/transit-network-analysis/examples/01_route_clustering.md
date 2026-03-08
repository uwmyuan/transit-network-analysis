# Example: Route Clustering & Classification (Module 01)

This example demonstrates how to classify transit routes based on their operational characteristics using the `route_clustering.py` script.

## Scenario
Analyze a set of routes in a new district to identify "Trunk", "Branch", and "Feeder" lines based on frequency and stop density.

## Commands

### 1. Simple K-means Clustering
Run the clustering script with default K-means (K=4).
```bash
python .agents/skills/transit-network-analysis/scripts/route_clustering.py \
    data/route_features.xlsx \
    --method kmeans \
    --clusters 4 \
    --output results/clustered_routes.xlsx
```

### 2. Density-based Clustering (DBSCAN)
Use DBSCAN to find natural groupings and identify outliers (atypical routes).
```bash
python .agents/skills/transit-network-analysis/scripts/route_clustering.py \
    data/route_features.xlsx \
    --method dbscan \
    --eps 0.5 \
    --min_samples 5 \
    --output results/dbscan_routes.xlsx
```

## Input Requirements
- **Features**: Frequency, Travel Time, Line Length, Number of Stops.
- **Fuzzy Mapping**: Ensure columns match `route_id`, `frequency`, etc.
