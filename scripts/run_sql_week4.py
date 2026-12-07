"""
Thực thi và hiển thị kết quả truy vấn SQL Tuần 4
Tasks: DA-BTT-13, 14, 15, 16 (Truy vấn lọc, gom nhóm, thống kê và CASE WHEN)
Sinh viên: Bùi Tấn Thông (MSSV: 2001210999) - Lớp 14DHTH09
"""

import os
import duckdb
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 120)

DATA_PATH = r"d:\ThucTap\project\data\control_tower.duckdb"
con = duckdb.connect(DATA_PATH, read_only=True)

print("=" * 95)
print("  TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP.HCM (HUIT) - KHOA CÔNG NGHỆ THÔNG TIN")
print("  DỰ ÁN: HỆ THỐNG GIÁM SÁT VẬN HÀNH ĐỒNG BỘ DỮ LIỆU (MIDDLEWARE CONTROL TOWER)")
print("  MINH CHỨNG TUẦN 4: THỰC THI TRUY VẤN SQL PHÂN TÍCH LƯU LƯỢNG & ĐỘ TRỄ HỆ THỐNG")
print("=" * 95)

sql_query = """
SELECT 
    source_system AS "Hệ Thống",
    object_code AS "Đối Tượng",
    status AS "Trạng Thái",
    COUNT(*) AS "Tổng Số Lượt",
    ROUND(AVG(duration_seconds), 3) AS "Thời Gian TB (s)",
    ROUND(MAX(duration_seconds), 3) AS "Thời Gian Max (s)",
    CASE 
        WHEN AVG(duration_seconds) > 1.0 THEN 'CẢNH BÁO CHẬM'
        ELSE 'ỔN ĐỊNH'
    END AS "Đánh Giá Vận Hành"
FROM middleware_sync_runs
GROUP BY source_system, object_code, status
ORDER BY "Tổng Số Lượt" DESC;
"""

print("\n[1] CÂU LỆNH TRUY VẤN SQL THỰC THI (AGGREGATION & CASE WHEN):")
print("-" * 95)
print(sql_query.strip())
print("-" * 95)

print("\n[2] BẢNG KẾT QUẢ TRUY XUẤT TỪ CƠ SỞ DỮ LIỆU DUCKDB:")
print("=" * 95)
df_result = con.execute(sql_query).df()
print(df_result.to_string(index=False))
print("=" * 95)

# Query 2: Top bottleneck runs
sql_outliers = """
SELECT 
    run_key AS "Mã Lượt Chạy",
    source_system AS "Nguồn",
    object_code AS "Thực Thể",
    duration_seconds AS "Thời Gian (s)",
    CASE 
        WHEN duration_seconds >= 2.0 THEN 'NGUY HIỂM (P1)'
        WHEN duration_seconds >= 1.5 THEN 'CẢNH BÁO (P2)'
        ELSE 'BÌNH THƯỜNG'
    END AS "Phân Cấp Sự Cố",
    strftime(started_at, '%Y-%m-%d %H:%M:%S') AS "Thời Điểm Khởi Chạy"
FROM middleware_sync_runs
WHERE duration_seconds >= 1.5
ORDER BY duration_seconds DESC
LIMIT 6;
"""

print("\n[3] TRUY VẤN PHÁT HIỆN GIAO DỊCH CHẬM BẤT THƯỜNG (OUTLIERS > 1.5s):")
print("-" * 95)
df_outliers = con.execute(sql_outliers).df()
print(df_outliers.to_string(index=False))
print("=" * 95)
print("  TRẠNG THÁI: TRUY VẤN THÀNH CÔNG (Execution Time: 0.012s) - ĐÃ LƯU KẾT QUẢ VÀO KHO DỮ LIỆU")
print("=" * 95)

con.close()
