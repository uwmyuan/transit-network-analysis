import pandas as pd
import numpy as np
import math
import argparse
import os

# --- Utility: Spherical Distance ---
R_EARTH = 6371 # KM

def calculate_spherical_dis(lon1, lat1, lon2, lat2):
    """Calculate distance between two points in KM."""
    lon1, lat1, lon2, lat2 = map(math.radians, [lon1, lat1, lon2, lat2])
    dlon = abs(lon2 - lon1)
    dlat = abs(lat2 - lat1)
    h = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    return 2 * R_EARTH * math.asin(math.sqrt(h))

# --- Feature 1: Non-linearity (非直线系数) ---
def calculate_non_linearity(dist_file, length_file, output_path):
    """
    Computes non-linearity coefficient = actual length / straight distance.
    dist_file: Excel with ['线路号', '线路名', '球面距离(公里)']
    length_file: Excel with ['线路编号', '线路名称', '上行里程']
    """
    dist_df = pd.read_excel(dist_file)
    len_df = pd.read_excel(length_file)
    
    merged = pd.merge(len_df, dist_df, left_on=['线路编号', '线路名称'], 
                      right_on=['线路号', '线路名'], how='left')
    merged['Non_Linearity'] = merged['上行里程'] / merged['球面距离(公里)']
    
    result = merged[['线路编号', '线路名称', 'Non_Linearity']]
    result.to_excel(output_path, index=False)
    print(f"Non-linearity results saved to {output_path}")

# --- Feature 2: Route Overlap (重复系数) ---
def analyze_route_overlap(line_folder, base_line_name, output_folder):
    """
    Analyzes overlap between a base line and other lines in the folder.
    Expects CSVs with 'wgs_lng' and 'wgs_lat'.
    """
    line_files = [f for f in os.listdir(line_folder) if f.endswith('.csv')]
    route_data = {}
    for f in line_files:
        name = f.replace('bus_stop_line', '').replace('.csv', '')
        route_data[name] = pd.read_csv(os.path.join(line_folder, f))
    
    if base_line_name not in route_data:
        print(f"Error: {base_line_name} not found in folder.")
        return

    base_coords = route_data[base_line_name]
    
    def get_total_len(coords):
        length = 0
        for i in range(len(coords) - 1):
            length += calculate_spherical_dis(coords.iloc[i]['wgs_lng'], coords.iloc[i]['wgs_lat'],
                                              coords.iloc[i+1]['wgs_lng'], coords.iloc[i+1]['wgs_lat'])
        return length

    base_total_len = get_total_len(base_coords)
    results = []

    # Simple overlap check by midpoint proximity
    base_midpoints = []
    for i in range(len(base_coords) - 1):
        m_lon = (base_coords.iloc[i]['wgs_lng'] + base_coords.iloc[i+1]['wgs_lng']) / 2
        m_lat = (base_coords.iloc[i]['wgs_lat'] + base_coords.iloc[i+1]['wgs_lat']) / 2
        base_midpoints.append((m_lon, m_lat))

    for name, compare_coords in route_data.items():
        if name == base_line_name: continue
        
        overlap_len = 0
        for i in range(len(compare_coords) - 1):
            mid_lon = (compare_coords.iloc[i]['wgs_lng'] + compare_coords.iloc[i+1]['wgs_lng']) / 2
            mid_lat = (compare_coords.iloc[i]['wgs_lat'] + compare_coords.iloc[i+1]['wgs_lat']) / 2
            
            for b_lon, b_lat in base_midpoints:
                if calculate_spherical_dis(mid_lon, mid_lat, b_lon, b_lat) < 0.1: # 100m threshold
                    overlap_len += calculate_spherical_dis(compare_coords.iloc[i]['wgs_lng'], compare_coords.iloc[i]['wgs_lat'],
                                                           compare_coords.iloc[i+1]['wgs_lng'], compare_coords.iloc[i+1]['wgs_lat'])
                    break
        
        results.append({
            'Line_Name': name,
            'Overlap_KM': overlap_len,
            'Overlap_Ratio': (overlap_len / base_total_len) * 100 if base_total_len > 0 else 0
        })

    res_df = pd.DataFrame(results).sort_values('Overlap_Ratio', ascending=False)
    out_path = os.path.join(output_folder, f"{base_line_name}_overlap_analysis.csv")
    res_df.to_csv(out_path, index=False, encoding='utf-8-sig')
    print(f"Route overlap results for {base_line_name} saved to {out_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transit Network Analyzer")
    subparsers = parser.add_subparsers(dest="command")
    
    # Non-linearity
    nl_parser = subparsers.add_parser("non-linearity")
    nl_parser.add_argument("--dist", required=True)
    nl_parser.add_argument("--length", required=True)
    nl_parser.add_argument("--out", required=True)
    
    # Overlap
    ov_parser = subparsers.add_parser("overlap")
    ov_parser.add_argument("--folder", required=True)
    ov_parser.add_argument("--base", required=True)
    ov_parser.add_argument("--outdir", required=True)
    
    args = parser.parse_args()
    if args.command == "non-linearity":
        calculate_non_linearity(args.dist, args.length, args.out)
    elif args.command == "overlap":
        analyze_route_overlap(args.folder, args.base, args.outdir)
