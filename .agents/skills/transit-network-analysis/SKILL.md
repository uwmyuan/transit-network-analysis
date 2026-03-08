---
name: transit-network-analysis
description: "This skill should be used when the user asks to analyze transit network data, calculate performance indicators, or process multi-source transit datasets like GPS, OD, and mobile signaling. It provides automated workflows for network evaluation and planning support."
category: analysis
risk: safe
source: local
tags: "[transit, transportation, data-analysis, urban-planning, smart-city]"
date_added: "2026-03-07"
version: "2.0.0"
author: "Antigravity Assistant"
---

# Transit Network Analysis Skill

Unified skill for transit network optimization and performance evaluation using consolidated "Super-Scripts". This skill follows the 16 functional modules from the transit planning system.

## Purpose
Automate transit network analysis including route clustering, OD data processing, efficiency metrics (non-linearity, overlap), passenger flow monitoring, and service evaluation.

## Triggers
- "分析公交数据" / "analyze transit data"
- "计算线网指标" / "calculate transit indicators"
- "线路聚类分级" / "route clustering and classification"
- "处理公交OD" / "process transit OD"
- "计算非直线系数" / "calculate non-linearity"
- "分析线路重叠" / "analyze route overlap"

## Core Capabilities & Workflows

### 1. Route Clustering & Classification
**Objective**: Classify routes based on multi-dimensional features using K-means or DBSCAN.
- **Script**: `scripts/route_clustering.py`
- **Execution**: `python .agents/skills/transit-network-analysis/scripts/route_clustering.py <input.xlsx> --method kmeans --clusters 4`

### 2. OD Data Processing & Coordinate Transformation
**Objective**: Clean raw OD, transform coordinates (GCJ02 -> WGS84), and aggregate grid pairs.
- **Script**: `scripts/od_processor.py`
- **Execution**: `python .agents/skills/transit-network-analysis/scripts/od_processor.py <input.csv> <output.xlsx> --combine`

### 3. Network Efficiency Analysis
**Objective**: Calculate non-linearity and analyze route overlap.
- **Script**: `scripts/network_analyzer.py`
- **Execution**:
    - *Non-linearity*: `python .../network_analyzer.py non-linearity --dist <dist.xlsx> --length <len.xlsx> --out <res.xlsx>`
    - *Route Overlap*: `python .../network_analyzer.py overlap --folder <lines_dir> --base <line_name> --outdir <out_dir>`

### 4. Passenger Flow & Load Factor Monitoring
**Objective**: Map passenger volume to route sections and calculate vehicle load factors.
- **Script**: `scripts/flow_monitor.py`
- **Execution**:
    - *Section Flow*: `python .../flow_monitor.py section-flow --stops <stops.xlsx> --ods <od1.xlsx> <od2.xlsx> --out <res.xlsx>`
    - *Load Factor*: `python .../flow_monitor.py load-factor --flow <flow.xlsx> --cap <cap.xlsx> --out <res.xlsx>`

### 5. Service Quality & Connectivity Evaluation
**Objective**: Calculate transfer coefficients and transit hub connectivity.
- **Script**: `scripts/service_evaluator.py`
- **Execution**:
    - *Transfer Coeff*: `python .../service_evaluator.py transfer --ods <od_files> --out <res.xlsx>`
    - *Hub Connectivity*: `python .../service_evaluator.py hub --stops <stops.xlsx> --out <res.xlsx>`

## Data Schema & Mapping (Fuzzy)

To handle varying data formats, the skill uses "Fuzzy Mapping". Ensure input data contains columns that semantically match the following:

### OD Data (Signaling/Card)
| Conceptual Field | Common Fuzzy Names (Alias) | Required for |
| :--- | :--- | :--- |
| **Origin X/Lon** | `o_x`, `o_lng`, `start_lon`, `wgs_o_lng` | Coordinate Transform |
| **Origin Y/Lat** | `o_y`, `o_lat`, `start_lat`, `wgs_o_lat` | Coordinate Transform |
| **Destination X/Lon** | `d_x`, `d_lng`, `end_lon`, `wgs_d_lng` | Coordinate Transform |
| **Destination Y/Lat** | `d_y`, `d_lat`, `end_lat`, `wgs_d_lat` | Coordinate Transform |
| **Grid ID** | `source_grid`, `target_grid`, `grid_no` | OD Aggregation |
| **Trip Count** | `FLAG`, `count`, `pax`, `trips` | OD Aggregation |

### Network & Stops Data
| Conceptual Field | Common Fuzzy Names (Alias) | Required for |
| :--- | :--- | :--- |
| **Route ID** | `线路号`, `线路编号`, `LINE_NO`, `route_id` | All Analysis |
| **Route Name** | `线路名称`, `线路名`, `route_name` | Clustering, Overlap |
| **Stop Name** | `站名`, `站点名称`, `stop_name` | Flow, Hubs |
| **Stop Order** | `站序`, `站点顺序`, `STOP_ORDER`, `index` | Section Flow |
| **Direction** | `方向`, `UP_DOWN`, `direction` | Section Flow |
| **Distance/Length** | `上行里程`, `里程`, `distance`, `length` | Non-linearity |
| **Straight Dist** | `球面距离(公里)`, `straight_dist` | Non-linearity |

### Flow & Capacity Data
| Conceptual Field | Common Fuzzy Names (Alias) | Required for |
| :--- | :--- | :--- |
| **Boarding Order** | `BOARDING_STOP_ORDER`, `上车点序号` | Section Flow |
| **Alighting Order** | `ALIGHTING_STOP_ORDER`, `下车点序号` | Section Flow |
| **Vehicle ID** | `车号`, `车辆编号`, `bus_no` | Load Factor |
| **Capacity** | `核定载人数`, `座位数`, `capacity` | Load Factor |
| **Transfer Line** | `TRANSFER_LINE`, `换乘线路` | Transfer Coeff |

## Technical Reference & Benchmarks
- **Scripts**: Located in `.agents/skills/transit-network-analysis/scripts/`.
- **Methodology**: Detailed normalization and AHP logic are documented in the [Logic Reference Guide](references/logic_reference.md).
- **Performance Benchmarks**: Industry-standard threshold values (non-linearity, overlap, etc.) are available in the [Indicator Reference Guide](references/indicator_reference.md).
- **Dependencies**: `pandas`, `sklearn`, `numpy`, `openpyxl`, `numba`.

## Usage Examples (16 Functional Points)
Comprehensive examples covering all 16 modules are available in the `/examples` directory:
- [01: Route Clustering & Classification](examples/01_route_clustering.md)
- [02, 04, 12, 14: Network Efficiency & Density](examples/02_network_efficiency.md)
- [05, 06: OD Processing & Coordinates](examples/03_od_processing.md)
- [07, 08, 11, 13: Flow & Capacity Monitoring](examples/04_flow_monitoring.md)
- [03, 09, 10, 15, 16: Service Evaluation & Prediction](examples/05_service_evaluation.md)
