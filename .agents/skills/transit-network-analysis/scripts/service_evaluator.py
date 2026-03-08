import pandas as pd
import numpy as np
import math
import argparse
import os
import re

def normalize_text(s):
    if pd.isna(s): return ""
    s = str(s).strip()
    s = re.sub(r'\s+', '', s)
    s = re.sub(r'[^\w\s]', '', s)
    return s

def haversine_dis(lat1, lon1, lat2, lon2):
    R = 6371000 # Meters
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlam = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlam/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def calculate_transfer_coefficient(od_files, output_path):
    """
    Computes transfer coefficient = 1 + (total_transfers / total_boardings).
    """
    stats = {} # {line: [boardings, transfers]}
    for f in od_files:
        print(f"Reading {f} for transfers...")
        df = pd.read_excel(f)
        df.columns = df.columns.str.upper()
        for _, row in df.iterrows():
            line = str(row.get('LINE_NO', '')).strip()
            if not line: continue
            if line not in stats: stats[line] = [0, 0]
            stats[line][0] += 1
            transfer = row.get('TRANSFER_LINE')
            if not pd.isna(transfer) and str(transfer).strip():
                stats[line][1] += 1
    
    results = []
    for line, (b, t) in stats.items():
        coeff = 1 + (t / b) if b > 0 else 1.0
        results.append({'Line': line, 'Transfer_Coefficient': round(coeff, 4)})
    
    res_df = pd.DataFrame(results)
    res_df.to_excel(output_path, index=False)
    print(f"Transfer coefficients saved to {output_path}")

def analyze_hub_connectivity(stops_file, output_path):
    """
    Counts shared and external hub connections for each line.
    """
    print(f"Reading stops from {stops_file}...")
    all_sheets = pd.read_excel(stops_file, sheet_name=None)
    
    line_data = {}
    for sheet, df in all_sheets.items():
        if all(col in df.columns for col in ['线路名', '站名', '经度', '纬度']):
            df['line_norm'] = df['线路名'].apply(normalize_text)
            df['stop_norm'] = df['站名'].apply(normalize_text)
            for line, group in df.groupby('line_norm'):
                line_data[line] = group.drop_duplicates('stop_norm')

    results = []
    for line_a, df_a in line_data.items():
        other_stops = set()
        for line_b, df_b in line_data.items():
            if line_a != line_b:
                other_stops.update(df_b['stop_norm'].tolist())
        
        shared_count = len(set(df_a['stop_norm']).intersection(other_stops))
        results.append({
            'Line_Name': line_a,
            'Shared_Stops': shared_count
        })
        
    res_df = pd.DataFrame(results)
    res_df.to_excel(output_path, index=False)
    print(f"Hub connectivity results saved to {output_path}")

def normalize_and_score(input_file, output_path, pos_cols=None, neg_cols=None):
    """
    Applies standard normalization and optional weighting for Route Health Index.
    Formula: (x - x_min) / (x_max - x_min) for positive indicators.
    """
    print(f"Reading indicators for scoring from {input_file}...")
    df = pd.read_excel(input_file)
    normalized_df = df.copy()
    
    pos_cols = pos_cols or []
    neg_cols = neg_cols or []
    
    for col in pos_cols:
        if col in df.columns:
            mn, mx = df[col].min(), df[col].max()
            if mx > mn:
                normalized_df[f'{col}_norm'] = (df[col] - mn) / (mx - mn)
            else:
                normalized_df[f'{col}_norm'] = 1.0

    for col in neg_cols:
        if col in df.columns:
            mn, mx = df[col].min(), df[col].max()
            if mx > mn:
                normalized_df[f'{col}_norm'] = (mx - df[col]) / (mx - mn)
            else:
                normalized_df[f'{col}_norm'] = 1.0

    # Calculate overall Health Score (simple average of normalized cols)
    norm_cols = [c for c in normalized_df.columns if c.endswith('_norm')]
    if norm_cols:
        normalized_df['Health_Score'] = normalized_df[norm_cols].mean(axis=1)
    
    normalized_df.to_excel(output_path, index=False)
    print(f"Health scores saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transit Service Evaluator")
    subparsers = parser.add_subparsers(dest="command")
    
    # Transfer
    tr_parser = subparsers.add_parser("transfer")
    tr_parser.add_argument("--ods", nargs='+', required=True)
    tr_parser.add_argument("--out", required=True)
    
    # Hub
    hb_parser = subparsers.add_parser("hub")
    hb_parser.add_argument("--stops", required=True)
    hb_parser.add_argument("--out", required=True)

    # Score
    sc_parser = subparsers.add_parser("score")
    sc_parser.add_argument("--input", required=True)
    sc_parser.add_argument("--pos", nargs='*', help="Positive indicators (higher better)")
    sc_parser.add_argument("--neg", nargs='*', help="Negative indicators (lower better)")
    sc_parser.add_argument("--out", required=True)
    
    args = parser.parse_args()
    if args.command == "transfer":
        calculate_transfer_coefficient(args.ods, args.out)
    elif args.command == "hub":
        analyze_hub_connectivity(args.stops, args.out)
    elif args.command == "score":
        normalize_and_score(args.input, args.out, args.pos, args.neg)
