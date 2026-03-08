# Example: Service Evaluation & Planning (Modules 03, 09, 10, 15, 16)

This example demonstrates high-level service evaluation, blind spot detection, and adjustment prediction.

## Commands

### 1. Route Health Index (Module 03 / 15)
Calculate a weighted score for route performance.
```bash
python .agents/skills/transit-network-analysis/scripts/service_evaluator.py \
    health-index \
    --metrics results/all_metrics.xlsx \
    --weights data/eval_weights.json \
    --out results/route_health.xlsx
```

### 2. Service Area Blind Spots (Module 10)
Identify areas with no stop coverage within 500m.
```bash
python .../service_evaluator.py blind-spots \
    --stops data/all_stops.xlsx \
    --grid data/city_grid.geojson \
    --out results/service_blind_spots.geojson
```

### 3. Hub Connectivity & Transfers (Module 09 / 11)
Evaluate how well the network feeds into rail or bus hubs.
```bash
python .../service_evaluator.py connectivity \
    --hubs data/metro_stations.xlsx \
    --stops data/bus_stops.xlsx \
    --out results/hub_efficiency.xlsx
```

### 4. Adjustment Prediction (Module 16)
Predict changes in passenger flow after removing or shortening a line.
```bash
python .../service_evaluator.py predict \
    --original_od data/od_matrix.xlsx \
    --adjustment data/removed_line.json \
    --out results/predicted_impact.xlsx
```
