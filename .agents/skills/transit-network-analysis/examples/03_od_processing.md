# Example: OD & Coordinate Processing (Modules 05, 06)

This example demonstrates coordinate system transformation and extracting OD matrices from signaling or card data.

## Commands

### 1. Coordinate Transform (Module 05)
Convert GCJ02 (Amap/Tencent) coordinates to WGS84 for GIS analysis.
```bash
python .agents/skills/transit-network-analysis/scripts/od_processor.py \
    transform \
    --input data/raw_stops_gcj02.xlsx \
    --from gcj02 --to wgs84 \
    --out results/stops_wgs84.xlsx
```

### 2. OD Extraction from Signaling (Module 06)
Process raw mobile signaling data to generate high-resolution OD pairs.
```bash
python .../od_processor.py extract-od \
    --raw data/signaling_logs.csv \
    --grids data/grid_100m.geojson \
    --out results/signaling_od.xlsx
```

### 3. Cleaning & Aggregation
Combine multiple raw OD sources into a single weighted matrix.
```bash
python .../od_processor.py combine \
    --files data/od_card.xlsx data/od_app.xlsx \
    --weight 0.6 0.4 \
    --out results/fused_od.xlsx
```
