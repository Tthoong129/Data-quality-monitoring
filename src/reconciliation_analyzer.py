"""Data Reconciliation Analyzer for Middleware Control Tower.
Task: DA-BTT-25 (Reconciliation report: compare count, keys, KPIs between source & target, detail missing & mismatch).
Author: Bui Tan Thong (2001210999) - Class 14DHTH09
"""
import os
import duckdb
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
DUCKDB_PATH = os.path.join(DATA_DIR, "control_tower.duckdb")
FIGURES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "reports", "figures"))
os.makedirs(FIGURES_DIR, exist_ok=True)


def run_reconciliation_analysis():
    """Extracts reconciliation summary, mismatch breakdown, and field drift metrics."""
    con = duckdb.connect(DUCKDB_PATH)
    
    # 1. Summary by Reconciliation Run
    recon_runs = con.execute("""
        SELECT 
            recon_run_key,
            bridge_code,
            object_code,
            status,
            source_count,
            target_count,
            (source_count - target_count) AS count_diff,
            ROUND(target_count * 100.0 / NULLIF(source_count, 0), 2) AS match_rate_pct
        FROM middleware_reconciliation_runs
        ORDER BY recon_run_key
    """).df()
    
    # 2. Mismatch Type Breakdown
    mismatch_type = con.execute("""
        SELECT 
            mismatch_type,
            COUNT(*) AS total_cases,
            ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM middleware_reconciliation_details), 2) AS pct_share
        FROM middleware_reconciliation_details
        GROUP BY mismatch_type
    """).df()
    
    # 3. Field Differences Frequency
    field_diffs = con.execute("""
        SELECT 
            source_field,
            target_field,
            COUNT(*) AS diff_count,
            ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM middleware_reconciliation_field_diffs), 2) AS diff_pct
        FROM middleware_reconciliation_field_diffs
        GROUP BY source_field, target_field
        ORDER BY diff_count DESC
    """).df()
    
    con.close()
    
    # Save CSVs
    recon_runs.to_csv(os.path.join(DATA_DIR, "recon_summary_runs.csv"), index=False, encoding='utf-8-sig')
    mismatch_type.to_csv(os.path.join(DATA_DIR, "recon_mismatch_types.csv"), index=False, encoding='utf-8-sig')
    field_diffs.to_csv(os.path.join(DATA_DIR, "recon_field_diffs.csv"), index=False, encoding='utf-8-sig')
    
    print("=== Reconciliation Summary by Run ===")
    print(recon_runs)
    print("\n=== Mismatch Types ===")
    print(mismatch_type)
    print("\n=== Top Field Diffs ===")
    print(field_diffs.head(10))
    
    # Visualizations
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Chart 1: Source vs Target Count
    x = range(len(recon_runs))
    width = 0.35
    labels = [f"{row['object_code']} ({row['recon_run_key'][:8]})" for _, row in recon_runs.iterrows()]
    axes[0].bar([i - width/2 for i in x], recon_runs['source_count'], width, label='Nguồn (Source EOS/ETS)', color='#3498DB')
    axes[0].bar([i + width/2 for i in x], recon_runs['target_count'], width, label='Đích (DataHub Target)', color='#2ECC71')
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels, rotation=25, ha='right', fontsize=9)
    axes[0].set_title("Đối Soát Số Lượng Bản Ghi (Source vs Target)", fontsize=12, fontweight='bold')
    axes[0].set_ylabel("Số lượng bản ghi")
    axes[0].legend()
    
    # Chart 2: Top Field Diffs
    if len(field_diffs) > 0:
        top_fields = field_diffs.head(8)
        sns.barplot(data=top_fields, x='diff_count', y='source_field', ax=axes[1], palette='Reds_r')
        axes[1].set_title("Top Các Trường Dữ Liệu Bị Sai Lệch (Field Drift)", fontsize=12, fontweight='bold')
        axes[1].set_xlabel("Số lượt lệch giá trị")
        axes[1].set_ylabel("Trường dữ liệu")
        for p in axes[1].patches:
            axes[1].annotate(f"{int(p.get_width())}", (p.get_width() + 1, p.get_y() + p.get_height() / 2),
                             va='center', fontsize=9, fontweight='bold')
                             
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "reconciliation_breakdown.png"), dpi=300)
    plt.close()
    print("Saved reconciliation_breakdown.png")
    return recon_runs, mismatch_type, field_diffs


if __name__ == "__main__":
    run_reconciliation_analysis()
