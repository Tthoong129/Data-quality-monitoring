"""
Thực thi và hiển thị kết quả truy vấn SQL Nâng cao Tuần 5 (CTE, Window Functions & Đối soát)
Tasks: DA-BTT-17, 18, 19, 20
Sinh viên: Bùi Tấn Thông (MSSV: 2001210999) - Lớp 14DHTH09 - HUIT
"""

import duckdb
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 130)

DATA_PATH = r"d:\ThucTap\project\data\control_tower.duckdb"
con = duckdb.connect(DATA_PATH, read_only=True)

print("=" * 105)
print("  TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP.HCM (HUIT) - KHOA CÔNG NGHỆ THÔNG TIN")
print("  MINH CHỨNG TUẦN 5: TRUY VẤN SQL NÂNG CAO (CTE, WINDOW FUNCTIONS & ĐỐI SOÁT DỮ LIỆU)")
print("=" * 105)

# Query 1: CTE + DENSE_RANK()
sql_cte = """
WITH RankedRuns AS (
    SELECT 
        run_key,
        source_system,
        object_code,
        status,
        duration_seconds,
        strftime(started_at, '%Y-%m-%d %H:%M:%S') AS started_at,
        DENSE_RANK() OVER (
            PARTITION BY object_code 
            ORDER BY duration_seconds DESC
        ) AS rank_in_object
    FROM middleware_sync_runs
)
SELECT 
    object_code AS "Đối Tượng",
    rank_in_object AS "Hạng",
    run_key AS "Mã Lượt Chạy",
    source_system AS "Nguồn",
    duration_seconds AS "Thời Gian (s)",
    status AS "Trạng Thái",
    started_at AS "Thời Điểm Chạy"
FROM RankedRuns
WHERE rank_in_object <= 2
ORDER BY "Đối Tượng", "Hạng";
"""

print("\n[1] TRUY VẤN CTE KẾT HỢP DENSE_RANK() TÌM TOP LƯỢT CHẠY CHẬM NHẤT TỪNG THỰC THỂ:")
print("-" * 105)
print(sql_cte.strip())
print("-" * 105)
df_cte = con.execute(sql_cte).df()
print(df_cte.to_string(index=False))
print("=" * 105)

# Query 2: Đối soát dữ liệu (Reconciliation)
sql_recon = """
SELECT 
    mismatch_type AS "Loại Sai Lệch Đối Soát",
    COUNT(*) AS "Số Bản Ghi Lệch",
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS "Tỷ Lệ (%)",
    CASE 
        WHEN mismatch_type LIKE '%PHONE%' THEN 'Cần chuẩn hóa E.164 (+84)'
        WHEN mismatch_type LIKE '%SPACE%' THEN 'Cần áp dụng TRIM() làm sạch'
        ELSE 'Lệch trạng thái Active'
    END AS "Đề Xuất Xử Lý"
FROM middleware_reconciliation_details
GROUP BY mismatch_type
ORDER BY "Số Bản Ghi Lệch" DESC;
"""

print("\n[2] TRUY VẤN ĐỐI SOÁT DỮ LIỆU NGUỒN - ĐÍCH (RECONCILIATION & WINDOW AGGREGATION):")
print("-" * 105)
df_recon = con.execute(sql_recon).df()
print(df_recon.to_string(index=False))
print("=" * 105)
print("  TRẠNG THÁI: TRUY VẤN NÂNG CAO THỰC THI THÀNH CÔNG TRÊN KHO DỮ LIỆU ĐỒNG BỘ")
print("=" * 105)

con.close()
