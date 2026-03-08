# Transit Network Analysis Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[中文版](README.md)

## 1. Skill Overview
This project is a powerful Transit Network Analysis & Evaluation Toolkit designed to provide scientific decision support for urban public transport optimization and planning. It leverages deep mining of multi-source big data, including smart card records, GPS positioning, mobile signaling, and Geographic Information Systems (GIS).

The toolkit is encapsulated as an Antigravity-compatible **Skill**, capable of automatically analyzing network structures, evaluating operational quality, monitoring passenger flow characteristics, and identifying system bottlenecks.

## 2. Use Cases
- **Network Health Check**: Periodically evaluate coverage, redundancy, and operational efficiency of the transit network.
- **Optimization Support**: Conduct passenger flow simulations or supply-demand matching analysis before adjusting routes or opening new ones.
- **Operational Monitoring**: Analyze vehicle load factors, average speeds, and departure intervals to identify service gaps.
- **Multi-source Data Fusion**: Combine smart card data with signaling and spatial data to reconstruct authentic passenger trip chains.

## 3. Core Capabilities (16 Functional Modules)
The toolkit covers **16 core functional modules** across the entire transit planning workflow:

- **Network Structure Evaluation**: Automatic calculation of network density, stop coverage (500m/300m ratios), and non-linearity coefficients.
- **Operational Performance**: Car-day mileage statistics, average speed analysis, and route overlap (co-linearity) identification.
- **Passenger Flow Monitoring**: Automated section-by-section load aggregation, daily/peak flow extraction, and load factor calculation.
- **Service & Connectivity**: Supply-demand matching indices (spatial matching), transfer coefficients, and hub connectivity evaluation.
- **Feature Clustering**: Route classification and leveling using DBSCAN or K-means based on operational characteristics.

## 4. Usage Examples
You can trigger analysis using natural language commands such as:
- *"Analyze transit network indicators in the provided dataset"*
- *"Cluster these routes to identify inefficient lines"*
- *"Calculate section flow and peak load factor based on transit data"*
- *"Process raw signaling OD data and transform to WGS84 coordinates"*

## 5. Data Requirements
For accurate analysis, input data should include the following fields (supports fuzzy mapping):
- **OD Data**: Origin/Destination coordinates, grid IDs, trip counts.
- **Network Data**: Route IDs, stop names, stop sequence, direction, inter-stop distances.
- **Vehicle/Capacity Data**: Vehicle IDs, rated capacity.

## 6. Key Outputs
Standardized analysis reports and visualizations are generated automatically, including:
- **Route Clustering Analysis**: Classification and leveling of routes based on features.
- **Section Flow Statistics**: Detailed distribution of passenger flow across segments.
- **Comprehensive Network Indicators**: Statistical tables containing various efficiency, quality, and coverage metrics.

## 7. Technical Stack
- **Core Language**: Python 3
- **Main Dependencies**: Pandas, Scikit-learn, Matplotlib, Openpyxl, Numba
- **Algorithms**: DBSCAN/K-means, spatial geometric analysis, high-performance text-based OD processing.

## License
This project is licensed under the [MIT License](LICENSE).
