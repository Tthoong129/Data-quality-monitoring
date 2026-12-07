"""Data Quality Rule Engine & Catalog for Middleware Control Tower.
Task: DA-BTT-24 (Quality rule catalog >= 10 rules across completeness, validity, uniqueness, consistency, severity).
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


QUALITY_RULES = [
    {
        "rule_id": "QR_01",
        "category": "Uniqueness",
        "name": "Duy nhất Khóa chính run_key",
        "table": "middleware_sync_runs",
        "field": "run_key",
        "severity": "CRITICAL",
        "description": "Mỗi lượt đồng bộ phải có một run_key duy nhất, không được trùng lặp.",
        "check_sql": """
            SELECT COUNT(*) - COUNT(DISTINCT run_key) AS failed_count, COUNT(*) AS total_count 
            FROM middleware_sync_runs
        """
    },
    {
        "rule_id": "QR_02",
        "category": "Completeness",
        "name": "Toàn vẹn correlation_key",
        "table": "middleware_sync_runs",
        "field": "correlation_key",
        "severity": "CRITICAL",
        "description": "Khóa tương quan (Correlation ID) không được phép NULL hoặc chuỗi rỗng.",
        "check_sql": """
            SELECT SUM(CASE WHEN correlation_key IS NULL OR TRIM(correlation_key) = '' THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM middleware_sync_runs
        """
    },
    {
        "rule_id": "QR_03",
        "category": "Validity",
        "name": "Hợp lệ Trạng thái Status",
        "table": "middleware_sync_runs",
        "field": "status",
        "severity": "HIGH",
        "description": "Giá trị status chỉ được nằm trong danh mục chuẩn: SUCCESS, FAILED, PENDING.",
        "check_sql": """
            SELECT SUM(CASE WHEN status NOT IN ('SUCCESS', 'FAILED', 'PENDING') THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM middleware_sync_runs
        """
    },
    {
        "rule_id": "QR_04",
        "category": "Validity",
        "name": "Hợp lệ Ngưỡng thời gian Duration",
        "table": "middleware_sync_runs",
        "field": "duration_seconds",
        "severity": "HIGH",
        "description": "Duration phải lớn hơn 0 và không vượt quá ngưỡng timeout 30.0 giây.",
        "check_sql": """
            SELECT SUM(CASE WHEN duration_seconds <= 0 OR duration_seconds > 30.0 THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM middleware_sync_runs
        """
    },
    {
        "rule_id": "QR_05",
        "category": "Consistency",
        "name": "Nhất quán Thời điểm Bắt đầu và Kết thúc",
        "table": "middleware_sync_runs",
        "field": "started_at, ended_at",
        "severity": "CRITICAL",
        "description": "Thời điểm ended_at phải lớn hơn hoặc bằng started_at.",
        "check_sql": """
            SELECT SUM(CASE WHEN ended_at < started_at THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM middleware_sync_runs
            WHERE started_at IS NOT NULL AND ended_at IS NOT NULL
        """
    },
    {
        "rule_id": "QR_06",
        "category": "Consistency",
        "name": "Đồng bộ cờ lỗi has_error khi Status FAILED",
        "table": "middleware_sync_runs",
        "field": "status, has_error",
        "severity": "HIGH",
        "description": "Khi status là FAILED, bắt buộc has_error phải mang giá trị TRUE.",
        "check_sql": """
            SELECT SUM(CASE WHEN status = 'FAILED' AND (has_error IS FALSE OR has_error IS NULL) THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM middleware_sync_runs
        """
    },
    {
        "rule_id": "QR_07",
        "category": "Validity",
        "name": "Hợp lệ Tên Nguồn Hệ thống (Source System)",
        "table": "middleware_sync_runs",
        "field": "source_system",
        "severity": "MEDIUM",
        "description": "Nguồn hệ thống phải thuộc danh mục hợp lệ: ETS, EOS, DATAHUB.",
        "check_sql": """
            SELECT SUM(CASE WHEN source_system NOT IN ('ETS', 'EOS', 'DATAHUB') THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM middleware_sync_runs
        """
    },
    {
        "rule_id": "QR_08",
        "category": "Completeness",
        "name": "Đầy đủ Master Code cho Đối tượng USER",
        "table": "middleware_sync_runs",
        "field": "master_code",
        "severity": "MEDIUM",
        "description": "Bản ghi USER đồng bộ thành công phải được gán Master Code hợp lệ.",
        "check_sql": """
            SELECT SUM(CASE WHEN object_code = 'USER' AND status = 'SUCCESS' AND (master_code IS NULL OR TRIM(master_code) = '') THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM middleware_sync_runs
            WHERE object_code = 'USER' AND status = 'SUCCESS'
        """
    },
    {
        "rule_id": "QR_09",
        "category": "Uniqueness / Referencing",
        "name": "Toàn vẹn tham chiếu Khóa ngoại Step -> Run",
        "table": "middleware_sync_steps",
        "field": "run_key",
        "severity": "CRITICAL",
        "description": "Mọi step_key phải tham chiếu đến một run_key tồn tại trong middleware_sync_runs.",
        "check_sql": """
            SELECT COUNT(*) AS failed_count, (SELECT COUNT(*) FROM middleware_sync_steps) AS total_count
            FROM middleware_sync_steps s
            LEFT JOIN middleware_sync_runs r ON s.run_key = r.run_key
            WHERE r.run_key IS NULL
        """
    },
    {
        "rule_id": "QR_10",
        "category": "Validity",
        "name": "Hợp lệ Thời gian Bước (duration_ms)",
        "table": "middleware_sync_steps",
        "field": "duration_ms",
        "severity": "MEDIUM",
        "description": "Thời gian bước duration_ms phải lớn hơn hoặc bằng 0.",
        "check_sql": """
            SELECT SUM(CASE WHEN duration_ms < 0 THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM middleware_sync_steps
        """
    },
    {
        "rule_id": "QR_11",
        "category": "Consistency",
        "name": "Nhất quán Cờ lỗi trong DataHub Sync Logs",
        "table": "datahub_sync_logs",
        "field": "status, has_error",
        "severity": "HIGH",
        "description": "Trong DataHub sync logs, nếu status là SUCCESS thì has_error không được là TRUE.",
        "check_sql": """
            SELECT SUM(CASE WHEN status = 'SUCCESS' AND has_error IS TRUE THEN 1 ELSE 0 END) AS failed_count,
                   COUNT(*) AS total_count
            FROM datahub_sync_logs
        """
    },
    {
        "rule_id": "QR_12",
        "category": "Referencing",
        "name": "Toàn vẹn Khóa đợt đối soát (Reconciliation Key)",
        "table": "middleware_reconciliation_details",
        "field": "recon_run_key",
        "severity": "CRITICAL",
        "description": "Mọi dòng chi tiết đối soát phải thuộc một đợt đối soát hợp lệ trong runs.",
        "check_sql": """
            SELECT COUNT(*) AS failed_count, (SELECT COUNT(*) FROM middleware_reconciliation_details) AS total_count
            FROM middleware_reconciliation_details d
            LEFT JOIN middleware_reconciliation_runs r ON d.recon_run_key = r.recon_run_key
            WHERE r.recon_run_key IS NULL
        """
    }
]


def evaluate_quality_rules():
    """Runs all 12 quality rules against DuckDB and generates report."""
    con = duckdb.connect(DUCKDB_PATH)
    results = []
    
    for r in QUALITY_RULES:
        res = con.execute(r['check_sql']).fetchone()
        failed = int(res[0]) if res[0] is not None else 0
        total = int(res[1]) if res[1] is not None else 0
        passed = total - failed
        pass_rate = round((passed / total * 100), 2) if total > 0 else 100.0
        status = "PASSED" if failed == 0 else "VIOLATED"
        
        results.append({
            "Mã Rule": r['rule_id'],
            "Tên Quy Tắc": r['name'],
            "Nhóm": r['category'],
            "Bảng": r['table'],
            "Mức Độ": r['severity'],
            "Tổng Kiểm Tra": total,
            "Số Vi Phạm": failed,
            "Tỷ Lệ Đạt (%)": pass_rate,
            "Trạng Thái": status
        })
        
    con.close()
    df_results = pd.DataFrame(results)
    
    # Save CSV
    out_csv = os.path.join(DATA_DIR, "data_quality_rule_catalog.csv")
    df_results.to_csv(out_csv, index=False, encoding='utf-8-sig')
    print("=== Data Quality Rule Catalog Evaluation ===")
    print(df_results[['Mã Rule', 'Tên Quy Tắc', 'Nhóm', 'Mức Độ', 'Số Vi Phạm', 'Tỷ Lệ Đạt (%)', 'Trạng Thái']])
    
    # Plot Quality Pass Rate Bar Chart
    plt.figure(figsize=(12, 6))
    colors = ['#2ECC71' if s == 'PASSED' else '#E74C3C' for s in df_results['Trạng Thái']]
    bars = plt.barh(df_results['Mã Rule'] + ": " + df_results['Tên Quy Tắc'], df_results['Tỷ Lệ Đạt (%)'], color=colors)
    plt.axvline(100.0, color='gray', linestyle='--', alpha=0.7)
    plt.xlabel("Tỷ Lệ Đạt Chuẩn (%)", fontsize=11, fontweight='bold')
    plt.title("Đánh Giá Chất Lượng Dữ Liệu: 12 Quy Tắc Kiểm Soát Vận Hành (Data Quality Catalog)", fontsize=13, fontweight='bold')
    plt.xlim(90, 102)
    
    for bar in bars:
        w = bar.get_width()
        plt.text(w + 0.2, bar.get_y() + bar.get_height()/2, f"{w:.1f}%", va='center', fontsize=10, fontweight='bold')
        
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "data_quality_rules_chart.png"), dpi=300)
    plt.close()
    print("Saved data_quality_rules_chart.png")
    return df_results


if __name__ == "__main__":
    evaluate_quality_rules()
