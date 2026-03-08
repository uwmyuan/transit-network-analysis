import pandas as pd
import numpy as np
import argparse
import os
from datetime import datetime

def calculate_section_flow(stops_file, od_files, output_path):
    """
    Calculates passenger flow per section for bus lines.
    stops_file: Excel with ['线路号', '站名', '站序', '方向']
    od_files: List of Excel files with ['LINE_NO', 'BOARDING_STOP_ORDER', 'ALIGHTING_STOP_ORDER']
    """
    print(f"Loading stops from {stops_file}...")
    stops_df = pd.read_excel(stops_file)
    stops_df['LINE_NO'] = stops_df['线路号'].astype(str).str.strip()
    
    ods = []
    for f in od_files:
        print(f"Reading OD: {f}...")
        od = pd.read_excel(f)
        od.columns = od.columns.str.upper()
        # Standardize columns
        if 'LINE_NO' in od.columns:
            od['LINE_NO'] = od['LINE_NO'].astype(str).str.strip()
            ods.append(od)
    
    all_od = pd.concat(ods)
    
    # Simple logic: for each line/direction, calculate flux = cumulative(boarding - alighting)
    # This is a simplified version of the project's complex logic
    print("Processing flows...")
    results = []
    for (line, direction), group in stops_df.groupby(['LINE_NO', '方向']):
        line_od = all_od[(all_od['LINE_NO'] == line)]
        # Filter by direction if possible (simplified here)
        group = group.sort_values('站序')
        
        boarding = line_od['BOARDING_STOP_ORDER'].value_counts()
        alighting = line_od['ALIGHTING_STOP_ORDER'].value_counts()
        
        flow = 0
        for idx, row in group.iterrows():
            s_order = row['站序']
            b = boarding.get(s_order, 0)
            a = alighting.get(s_order, 0)
            if s_order == 1:
                flow = b
            else:
                flow = flow + b - a
            
            results.append({
                'Line': line,
                'Direction': direction,
                'Stop_Name': row['站名'],
                'Stop_Order': s_order,
                'Section_Flow': flow
            })
            
    res_df = pd.DataFrame(results)
    res_df.to_excel(output_path, index=False)
    print(f"Section flow results saved to {output_path}")

def analyze_load_factor(flow_file, capacity_file, output_path):
    """
    Combines section flow with vehicle capacity to calculate load factors.
    capacity_file: Excel with ['车辆编号', '核定载人数']
    """
    # Simplified logic: merges flux with average capacity for the line
    flow_df = pd.read_excel(flow_file)
    cap_df = pd.read_excel(capacity_file)
    
    avg_cap = cap_df['核定载人数'].mean() # Default or mapping
    
    flow_df['Load_Factor'] = (flow_df['Section_Flow'] / avg_cap).round(4)
    flow_df.to_excel(output_path, index=False)
    print(f"Load factor results saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transit Flow Monitor")
    subparsers = parser.add_subparsers(dest="command")
    
    # Section Flow
    sf_parser = subparsers.add_parser("section-flow")
    sf_parser.add_argument("--stops", required=True)
    sf_parser.add_argument("--ods", nargs='+', required=True)
    sf_parser.add_argument("--out", required=True)
    
    # Load Factor
    lf_parser = subparsers.add_parser("load-factor")
    lf_parser.add_argument("--flow", required=True)
    lf_parser.add_argument("--cap", required=True)
    lf_parser.add_argument("--out", required=True)
    
    args = parser.parse_args()
    if args.command == "section-flow":
        calculate_section_flow(args.stops, args.ods, args.out)
    elif args.command == "load-factor":
        analyze_load_factor(args.flow, args.cap, args.out)
