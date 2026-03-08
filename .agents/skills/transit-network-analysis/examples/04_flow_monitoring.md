# Example: Flow & Capacity Monitoring (Modules 07, 08, 11, 13)

This example monitors passenger flow patterns, section loads, and service frequency.

## Commands

### 1. Section Flow Analysis (Module 07 / 08)
Map passenger volumes to specific route segments.
```bash
python .agents/skills/transit-network-analysis/scripts/flow_monitor.py \
    section-flow \
    --stops data/line_A_stops.xlsx \
    --ods data/od_peak.xlsx \
    --out results/flow_line_A.xlsx
```

### 2. Load Factor & Peak Stats (Module 13)
Calculate peak-hour load factors based on vehicle capacity.
```bash
python .../flow_monitor.py load-factor \
    --flow results/flow_line_A.xlsx \
    --cap data/vehicle_fleet.xlsx \
    --out results/peak_loads.xlsx
```

### 3. Headway / Frequency Analysis (Module 11)
Evaluate the regularity and frequency of departures.
```bash
python .../flow_monitor.py frequency \
    --gps data/bus_gps_logs.csv \
    --out results/headway_stats.xlsx
```
