import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN, KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns
import platform
import argparse
import os

def setup_chinese_font():
    """Configure matplotlib for Chinese font support."""
    system = platform.system()
    if system == "Windows":
        chinese_fonts = ['SimHei', 'Microsoft YaHei', 'SimSun']
    elif system == "Darwin":
        chinese_fonts = ['PingFang SC', 'STHeiti']
    else:
        chinese_fonts = ['WenQuanYi Micro Hei', 'Noto Sans CJK SC']
    
    from matplotlib import rcParams
    import matplotlib.font_manager as fm
    available_fonts = [f.name for f in fm.fontManager.ttflist]
    for font in chinese_fonts:
        if font in available_fonts:
            rcParams['font.sans-serif'] = [font] + chinese_fonts
            break
    rcParams['axes.unicode_minus'] = False

def clean_data(features):
    """Clean features by handling non-numeric values with column means."""
    features_cleaned = features.copy()
    for col in features.columns:
        numeric_values = pd.to_numeric(features[col], errors='coerce')
        mean_value = numeric_values.dropna().mean()
        features_cleaned[col] = numeric_values.fillna(mean_value)
    return features_cleaned

def perform_clustering(file_path, method='kmeans', n_clusters=4, eps=0.5, min_samples=5):
    """Perform transit route clustering and classification."""
    setup_chinese_font()
    df = pd.read_excel(file_path)
    
    # Selection based on the project's standard template:
    # Samples in Col B, Features in Col G to O (index 6:15)
    labels = df.iloc[:, 1]
    features = df.iloc[:, 6:15]
    
    features_clean = clean_data(features)
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features_clean)
    
    if method == 'kmeans':
        model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    else:
        model = DBSCAN(eps=eps, min_samples=min_samples)
        
    cluster_labels = model.fit_predict(features_scaled)
    
    result_df = pd.DataFrame({
        'Route_Name': labels,
        'Cluster_ID': cluster_labels
    })
    
    for col in features_clean.columns:
        result_df[f'Feature_{col}'] = features_clean[col]
        
    output_csv = 'clustering_results_unified.csv'
    result_df.to_csv(output_csv, index=False, encoding='utf-8-sig')
    print(f"Results saved to {output_csv}")
    return result_df

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transit Route Clustering Utility")
    parser.add_argument("input", help="Path to input Excel file")
    parser.add_argument("--method", choices=['kmeans', 'dbscan'], default='kmeans', help="Clustering method")
    parser.add_argument("--clusters", type=int, default=4, help="Number of clusters for K-means")
    args = parser.parse_args()
    
    if os.path.exists(args.input):
        perform_clustering(args.input, method=args.method, n_clusters=args.clusters)
    else:
        print(f"Error: File {args.input} not found.")
