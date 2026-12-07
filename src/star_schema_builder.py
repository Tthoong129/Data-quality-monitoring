"""Star Schema Builder & Semantic Model Architecture for Middleware Control Tower.
Tasks: DA-BTT-27 (Grain & Fact/Dim), DA-BTT-28 (Star Schema Design), DA-BTT-29 (Relationships).
Author: Bui Tan Thong (2001210999) - Class 14DHTH09
"""
import os
import duckdb
import pandas as pd
import matplotlib.pyplot as plt

DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
DUCKDB_PATH = os.path.join(DATA_DIR, "control_tower.duckdb")
FIGURES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "reports", "figures"))
os.makedirs(FIGURES_DIR, exist_ok=True)


def build_star_schema():
    """Constructs Star Schema tables in DuckDB and exports them to CSV for Power BI."""
    con = duckdb.connect(DUCKDB_PATH)
    
    # 1. Dim_SourceSystem
    con.execute("""
        CREATE OR REPLACE TABLE Dim_SourceSystem AS
        SELECT 
            ROW_NUMBER() OVER(ORDER BY source_system) AS source_key,
            source_system AS source_code,
            CASE 
                WHEN source_system = 'ETS' THEN 'ETS Education Gateway'
                WHEN source_system = 'EOS' THEN 'EOS Operations Platform'
                WHEN source_system = 'DATAHUB' THEN 'Enterprise DataHub Hub'
                ELSE source_system
            END AS source_name,
            'ACTIVE' AS status
        FROM (SELECT DISTINCT source_system FROM middleware_sync_runs WHERE source_system IS NOT NULL)
    """)
    
    # 2. Dim_Object
    con.execute("""
        CREATE OR REPLACE TABLE Dim_Object AS
        SELECT 
            ROW_NUMBER() OVER(ORDER BY object_code) AS object_key,
            object_code,
            CASE 
                WHEN object_code = 'USER' THEN 'Người dùng hệ thống'
                WHEN object_code = 'TASK' THEN 'Công việc & Nhiệm vụ'
                WHEN object_code = 'PROJECT' THEN 'Dự án đào tạo / phát triển'
                WHEN object_code = 'PROJECT_MEMBER' THEN 'Thành viên dự án'
                WHEN object_code = 'PROFILE' THEN 'Hồ sơ người dùng'
                WHEN object_code = 'EMPLOYEE' THEN 'Nhân sự vận hành'
                WHEN object_code = 'ORGANIZATION' THEN 'Tổ chức / Đơn vị'
                ELSE object_code
            END AS object_name,
            CASE 
                WHEN object_code IN ('USER', 'PROFILE', 'EMPLOYEE') THEN 'Identity Domain'
                WHEN object_code IN ('TASK', 'PROJECT', 'PROJECT_MEMBER') THEN 'Project Domain'
                ELSE 'System Domain'
            END AS domain_group
        FROM (SELECT DISTINCT object_code FROM middleware_sync_runs WHERE object_code IS NOT NULL)
    """)
    
    # 3. Fact_SyncRuns (Grain: 1 bản ghi = 1 lượt đồng bộ của 1 record qua middleware)
    con.execute("""
        CREATE OR REPLACE TABLE Fact_SyncRuns AS
        SELECT 
            r.run_key,
            CAST(strftime(r.started_at, '%Y%m%d') AS INTEGER) AS date_key,
            s.source_key,
            o.object_key,
            r.correlation_key,
            r.status,
            r.duration_seconds,
            r.has_error,
            CASE WHEN r.status = 'SUCCESS' THEN 1 ELSE 0 END AS is_success,
            CASE WHEN r.status = 'FAILED' OR r.has_error = TRUE THEN 1 ELSE 0 END AS is_failure,
            ROUND(epoch(r.started_at) - epoch(r.created_at), 3) AS queue_latency_sec,
            r.started_at,
            r.ended_at
        FROM middleware_sync_runs r
        JOIN Dim_SourceSystem s ON r.source_system = s.source_code
        JOIN Dim_Object o ON r.object_code = o.object_code
    """)
    
    # 4. Fact_Reconciliation (Grain: 1 bản ghi = 1 chi tiết lệch giữa Source và Target)
    con.execute("""
        CREATE OR REPLACE TABLE Fact_Reconciliation AS
        SELECT 
            d.detail_key,
            d.recon_run_key,
            r.bridge_code,
            o.object_key,
            d.source_record_key,
            d.mismatch_type,
            COALESCE(diff_counts.diff_field_count, 0) AS diff_field_count
        FROM middleware_reconciliation_details d
        JOIN middleware_reconciliation_runs r ON d.recon_run_key = r.recon_run_key
        JOIN Dim_Object o ON r.object_code = o.object_code
        LEFT JOIN (
            SELECT detail_key, COUNT(*) AS diff_field_count 
            FROM middleware_reconciliation_field_diffs 
            GROUP BY detail_key
        ) diff_counts ON d.detail_key = diff_counts.detail_key
    """)
    
    # Export tables to CSV for Power BI consumption
    tables = ['Dim_SourceSystem', 'Dim_Object', 'Fact_SyncRuns', 'Fact_Reconciliation']
    for t in tables:
        df = con.execute(f"SELECT * FROM {t}").df()
        df.to_csv(os.path.join(DATA_DIR, f"{t}.csv"), index=False, encoding='utf-8-sig')
        print(f"Exported {t}: {len(df)} rows")
        
    con.close()
    
    # Draw Star Schema Architectural Diagram
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.axis('off')
    
    # Center Fact
    fact_box = dict(boxstyle="round,pad=0.8", fc="#EBF5FB", ec="#2980B9", lw=2)
    ax.text(0.5, 0.5, "FACT_SYNCRUNS\n(Grain: 1 Sync Run per record)\n-------------------------\n* run_key (PK)\n# date_key (FK)\n# source_key (FK)\n# object_key (FK)\n- correlation_key\n- duration_seconds\n- status\n- is_success / is_failure\n- queue_latency_sec",
            ha="center", va="center", bbox=fact_box, fontsize=10, fontweight='bold')
            
    # Dimension Boxes
    dim_box = dict(boxstyle="round,pad=0.6", fc="#EAFAF1", ec="#27AE60", lw=2)
    
    # Dim Date (Top)
    ax.text(0.5, 0.9, "DIM_DATE\n------------------\n* date_key (PK)\n- full_date\n- year, quarter, month\n- week_of_year, day_name",
            ha="center", va="center", bbox=dim_box, fontsize=9)
            
    # Dim Source (Left)
    ax.text(0.15, 0.5, "DIM_SOURCESYSTEM\n------------------\n* source_key (PK)\n- source_code (ETS/EOS)\n- source_name\n- status",
            ha="center", va="center", bbox=dim_box, fontsize=9)
            
    # Dim Object (Right)
    ax.text(0.85, 0.5, "DIM_OBJECT\n------------------\n* object_key (PK)\n- object_code (USER/TASK)\n- object_name\n- domain_group",
            ha="center", va="center", bbox=dim_box, fontsize=9)
            
    # Fact Recon (Bottom)
    recon_box = dict(boxstyle="round,pad=0.6", fc="#FADBD8", ec="#C0392B", lw=2)
    ax.text(0.5, 0.12, "FACT_RECONCILIATION\n------------------\n* detail_key (PK)\n# object_key (FK)\n- mismatch_type (FIELD_DIFF)\n- diff_field_count",
            ha="center", va="center", bbox=recon_box, fontsize=9)
            
    # Relationship Arrows
    arrow_props = dict(facecolor='#34495E', edgecolor='#34495E', width=1.5, headwidth=8, headlength=8, shrink=0.1)
    # Dim Date -> Fact
    ax.annotate("1 : N (Active)", xy=(0.5, 0.65), xytext=(0.5, 0.78), arrowprops=arrow_props, ha="center", fontsize=9, fontweight='bold', color='#2C3E50')
    # Dim Source -> Fact
    ax.annotate("1 : N (Active)", xy=(0.36, 0.5), xytext=(0.28, 0.5), arrowprops=arrow_props, ha="center", fontsize=9, fontweight='bold', color='#2C3E50')
    # Dim Object -> Fact
    ax.annotate("1 : N (Active)", xy=(0.64, 0.5), xytext=(0.72, 0.5), arrowprops=arrow_props, ha="center", fontsize=9, fontweight='bold', color='#2C3E50')
    # Dim Object -> Fact Recon
    ax.annotate("1 : N", xy=(0.6, 0.18), xytext=(0.78, 0.38), arrowprops=arrow_props, ha="center", fontsize=9, fontweight='bold', color='#2C3E50')
    
    plt.title("SƠ ĐỒ MÔ HÌNH DỮ LIỆU PHÂN TÍCH STAR SCHEMA (TASK DA-BTT-28 & DA-BTT-29)\nMiddleware Control Tower & Data Sync Monitoring", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "star_schema_model.png"), dpi=300)
    plt.close()
    print("Saved star_schema_model.png")


if __name__ == "__main__":
    from date_dimension import generate_date_dimension
    generate_date_dimension()
    build_star_schema()
