import pandas as pd
import math
import argparse
import os

# --- Coordinate Transformation Constants ---
x_pi = float(3.14159265358979324 * 3000.0 / 180.0)
pi = float(3.1415926535897932384626)
ee = float(0.00669342162296594323)
a = float(6378245.0)

def transformlat(lng, lat):
    ret = -100.0 + 2.0 * lng + 3.0 * lat + 0.2 * lat * lat + 0.1 * lng * lat + 0.2 * math.sqrt(abs(lng))
    ret += (20.0 * math.sin(6.0 * lng * pi) + 20.0 * math.sin(2.0 * lng * pi)) * 2.0 / 3.0
    ret += (20.0 * math.sin(lat * pi) + 40.0 * math.sin(lat / 3.0 * pi)) * 2.0 / 3.0
    ret += (160.0 * math.sin(lat / 12.0 * pi) + 320 * math.sin(lat * pi / 30.0)) * 2.0 / 3.0
    return ret

def transformlng(lng, lat):
    ret = 300.0 + lng + 2.0 * lat + 0.1 * lng * lng + 0.1 * lng * lat + 0.1 * math.sqrt(abs(lng))
    ret += (20.0 * math.sin(6.0 * lng * pi) + 20.0 * math.sin(2.0 * lng * pi)) * 2.0 / 3.0
    ret += (20.0 * math.sin(lng * pi) + 40.0 * math.sin(lng / 3.0 * pi)) * 2.0 / 3.0
    ret += (150.0 * math.sin(lng / 12.0 * pi) + 300.0 * math.sin(lng / 30.0 * pi)) * 2.0 / 3.0
    return ret

def gcj02towgs84(lng, lat):
    dlat = transformlat(lng - 105.0, lat - 35.0)
    dlng = transformlng(lng - 105.0, lat - 35.0)
    radlat = lat / 180.0 * pi
    magic = math.sin(radlat)
    magic = 1 - ee * magic * magic
    sqrtmagic = math.sqrt(magic)
    dlat = (dlat * 180.0) / ((a * (1 - ee)) / (magic * sqrtmagic) * pi)
    dlng = (dlng * 180.0) / (a / sqrtmagic * math.cos(radlat) * pi)
    mglat = lat + dlat
    mglng = lng + dlng
    return lng * 2 - mglng, lat * 2 - mglat

def process_od_file(input_path, output_path, combine=True):
    """
    Consolidated OD processing: reads raw OD, applies coordinate transform, 
    and optionally aggregates (reorganizes) the data.
    """
    print(f"Reading {input_path}...")
    if input_path.endswith('.csv'):
        df = pd.read_csv(input_path)
    else:
        df = pd.read_excel(input_path)
    
    # Coordinate cleanup (GCJ02 to WGS84)
    # Assumes columns 'o_x', 'o_y', 'd_x', 'd_y' exist
    if all(col in df.columns for col in ['o_x', 'o_y', 'd_x', 'd_y']):
        print("Transforming coordinates to WGS84...")
        wgs_o = df.apply(lambda row: gcj02towgs84(row['o_x'], row['o_y']), axis=1)
        wgs_d = df.apply(lambda row: gcj02towgs84(row['d_x'], row['d_y']), axis=1)
        df['wgs_o_lng'] = [p[0] for p in wgs_o]
        df['wgs_o_lat'] = [p[1] for p in wgs_o]
        df['wgs_d_lng'] = [p[0] for p in wgs_d]
        df['wgs_d_lat'] = [p[1] for p in wgs_d]
    
    if combine:
        print("Aggregating OD pairs...")
        df['FLAG'] = 1
        # Aggregation logic from reorganize_OD.py
        pax_df = df.groupby(['source_grid', 'target_grid']).agg({
            'FLAG': 'sum',
            'wgs_o_lng': 'first',
            'wgs_o_lat': 'first',
            'wgs_d_lng': 'first',
            'wgs_d_lat': 'first',
            'distance': 'first',
            'duration': 'mean'
        }).reset_index()
        pax_df.rename(columns={'FLAG': 'pax'}, inplace=True)
        pax_df.to_excel(output_path, index=False)
        print(f"Aggregated results saved to {output_path}")
    else:
        df.to_csv(output_path, index=False)
        print(f"Cleaned coordinates saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Consolidated Transit OD Processor")
    parser.add_argument("input", help="Path to raw OD file (CSV/Excel)")
    parser.add_argument("output", help="Path to save processed results")
    parser.add_argument("--combine", action="store_true", help="Aggregate data by grid pairs")
    args = parser.parse_args()
    
    if os.path.exists(args.input):
        process_od_file(args.input, args.output, combine=args.combine)
    else:
        print(f"Error: {args.input} not found.")
