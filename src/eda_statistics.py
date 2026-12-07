"""Exploratory Data Analysis (EDA) and Statistical Profiling for Middleware Control Tower.
Tasks: DA-BTT-21 (Descriptive Stats), DA-BTT-22 (Outlier Analysis), DA-BTT-23 (Segmentation).
Author: Bui Tan Thong (2001210999) - Class 14DHTH09
"""
import os
import duckdb
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['axes.unicode_minus'] = False

DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
DUCKDB_PATH = os.path.join(DATA_DIR, "control_tower.duckdb")
FIGURES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "reports", "figures"))
os.makedirs(FIGURES_DIR, exist_ok=True)


def run_descriptive_stats():
    """Task DA-BTT-21: Compute comprehensive descriptive statistics."""
    con = duckdb.connect(DUCKDB_PATH)
    df = con.execute("""
        SELECT 
            run_key, source_system, object_code, status, duration_seconds,
            started_at, created_at,
            (epoch(started_at) - epoch(created_at)) AS queue_latency_sec
        FROM middleware_sync_runs
        WHERE duration_seconds IS NOT NULL
    """).df()
    con.close()
    
    dur = df['duration_seconds']
    stats_dict = {
        'Chỉ số thống kê': [
            'Tổng số bản ghi (Count)',
            'Giá trị trung bình (Mean)',
            'Độ lệch chuẩn (Std Dev)',
            'Giá trị nhỏ nhất (Min)',
            'Phân vị 25% (Q1)',
            'Trung vị (Median / Q2)',
            'Phân vị 75% (Q3)',
            'Phân vị 90% (P90)',
            'Phân vị 95% (P95)',
            'Phân vị 99% (P99)',
            'Giá trị lớn nhất (Max)',
            'Độ lệch (Skewness)',
            'Độ nhọn (Kurtosis)'
        ],
        'Thời gian thực thi (Duration - Giây)': [
            f"{len(dur):,}",
            f"{dur.mean():.4f}",
            f"{dur.std():.4f}",
            f"{dur.min():.4f}",
            f"{dur.quantile(0.25):.4f}",
            f"{dur.median():.4f}",
            f"{dur.quantile(0.75):.4f}",
            f"{dur.quantile(0.90):.4f}",
            f"{dur.quantile(0.95):.4f}",
            f"{dur.quantile(0.99):.4f}",
            f"{dur.max():.4f}",
            f"{dur.skew():.4f}",
            f"{dur.kurt():.4f}"
        ]
    }
    stats_df = pd.DataFrame(stats_dict)
    
    # Save to CSV
    csv_out = os.path.join(DATA_DIR, "stat_descriptive_summary.csv")
    stats_df.to_csv(csv_out, index=False, encoding='utf-8-sig')
    print("Descriptive stats computed successfully:\n", stats_df)
    return df, stats_df


def detect_outliers_iqr(df):
    """Task DA-BTT-22: Detect outliers using IQR method and investigate causes."""
    dur = df['duration_seconds']
    q1 = dur.quantile(0.25)
    q3 = dur.quantile(0.75)
    iqr = q3 - q1
    lower_bound = max(0, q1 - 1.5 * iqr)
    upper_bound = q3 + 1.5 * iqr
    
    outliers = df[(dur < lower_bound) | (dur > upper_bound)].copy()
    outliers = outliers.sort_values(by='duration_seconds', ascending=False)
    
    print(f"\n--- Outlier Detection (IQR Method) ---")
    print(f"Q1: {q1:.4f}s | Q3: {q3:.4f}s | IQR: {iqr:.4f}s")
    print(f"Lower Bound: {lower_bound:.4f}s | Upper Bound: {upper_bound:.4f}s")
    print(f"Detected Outliers count: {len(outliers)} ({len(outliers)/len(df)*100:.2f}%)")
    
    # Save outlier list
    outlier_csv = os.path.join(DATA_DIR, "stat_outliers_iqr.csv")
    outliers.to_csv(outlier_csv, index=False, encoding='utf-8-sig')
    
    # Plot Outlier Boxplot and Distribution
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Boxplot
    sns.boxplot(y=df['duration_seconds'], ax=axes[0], color='#4A90E2', flierprops={'markerfacecolor':'#E74C3C', 'markersize':5})
    axes[0].axhline(upper_bound, color='red', linestyle='--', label=f'Upper Threshold ({upper_bound:.2f}s)')
    axes[0].set_title("Biểu đồ Boxplot Phát hiện Outlier (Duration)", fontsize=13, fontweight='bold')
    axes[0].set_ylabel("Thời gian thực thi (giây)")
    axes[0].legend()
    
    # Histogram + KDE
    sns.histplot(df['duration_seconds'], kde=True, ax=axes[1], color='#2ECC71', bins=30)
    axes[1].axvline(upper_bound, color='red', linestyle='--', label=f'Upper Threshold ({upper_bound:.2f}s)')
    axes[1].axvline(dur.median(), color='blue', linestyle=':', label=f'Median ({dur.median():.2f}s)')
    axes[1].set_title("Phân bố Thời gian thực thi & Phân vị", fontsize=13, fontweight='bold')
    axes[1].set_xlabel("Thời gian thực thi (giây)")
    axes[1].set_ylabel("Tần suất (Số lượt chạy)")
    axes[1].legend()
    
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "eda_outliers_distribution.png"), dpi=300)
    plt.close()
    print("Saved eda_outliers_distribution.png")
    return outliers


def analyze_segmentation(df):
    """Task DA-BTT-23: Compare metrics across Source System and Object dimensions."""
    # 1. By Source System
    src_agg = df.groupby('source_system').agg(
        total_runs=('run_key', 'count'),
        avg_duration=('duration_seconds', 'mean'),
        median_duration=('duration_seconds', 'median'),
        max_duration=('duration_seconds', 'max'),
        success_rate=('status', lambda s: (s == 'SUCCESS').mean() * 100)
    ).reset_index()
    
    # 2. By Object Code
    obj_agg = df.groupby('object_code').agg(
        total_runs=('run_key', 'count'),
        avg_duration=('duration_seconds', 'mean'),
        median_duration=('duration_seconds', 'median'),
        max_duration=('duration_seconds', 'max'),
        success_rate=('status', lambda s: (s == 'SUCCESS').mean() * 100)
    ).reset_index().sort_values(by='total_runs', ascending=False)
    
    print("\n--- Segmentation by Source System ---")
    print(src_agg)
    print("\n--- Segmentation by Object Code ---")
    print(obj_agg)
    
    # Save CSVs
    src_agg.to_csv(os.path.join(DATA_DIR, "stat_segment_by_source.csv"), index=False, encoding='utf-8-sig')
    obj_agg.to_csv(os.path.join(DATA_DIR, "stat_segment_by_object.csv"), index=False, encoding='utf-8-sig')
    
    # Plot Segmentation Comparison
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))
    
    # Barplot Source System Duration
    sns.barplot(data=src_agg, x='source_system', y='avg_duration', ax=axes[0], palette=['#3498DB', '#E67E22'])
    axes[0].set_title("Thời gian xử lý trung bình theo Nguồn (ETS vs EOS)", fontsize=12, fontweight='bold')
    axes[0].set_ylabel("Thời gian (giây)")
    axes[0].set_xlabel("Nguồn dữ liệu")
    for p in axes[0].patches:
        axes[0].annotate(f"{p.get_height():.2f}s", (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                         ha='center', va='center', color='white', fontweight='bold')
                         
    # Barplot Object Duration
    sns.barplot(data=obj_agg, x='object_code', y='avg_duration', ax=axes[1], palette='Blues_r')
    axes[1].set_title("Thời gian xử lý trung bình theo Đối tượng (Object)", fontsize=12, fontweight='bold')
    axes[1].set_ylabel("Thời gian (giây)")
    axes[1].set_xlabel("Đối tượng")
    for p in axes[1].patches:
        axes[1].annotate(f"{p.get_height():.2f}s", (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                         ha='center', va='center', color='white', fontweight='bold')
                         
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "eda_segmentation_comparison.png"), dpi=300)
    plt.close()
    print("Saved eda_segmentation_comparison.png")


if __name__ == "__main__":
    df, stats = run_descriptive_stats()
    detect_outliers_iqr(df)
    analyze_segmentation(df)
