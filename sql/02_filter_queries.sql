-- 1. Lọc các lượt chạy bị lỗi hoặc có cảnh báo sự cố
SELECT 
    run_key,
    correlation_key,
    source_system,
    object_code,
    source_record_key,
    status,
    COALESCE(master_code, 'CHUA_CAP_MA') AS master_code_display,
    duration_seconds,
    started_at
FROM middleware_sync_runs
WHERE status = 'FAILED' OR has_error = TRUE;


-- 2. Lọc các lượt đồng bộ chạy chậm vượt ngưỡng 1.5 giây
SELECT 
    run_key,
    source_system,
    object_code,
    duration_seconds,
    CASE 
        WHEN duration_seconds >= 2.0 THEN 'Rất chậm (> 2s)'
        WHEN duration_seconds >= 1.5 THEN 'Cảnh báo chậm (1.5s - 2s)'
        ELSE 'Bình thường'
    END AS muc_do_tre,
    started_at
FROM middleware_sync_runs
WHERE duration_seconds >= 1.5
ORDER BY duration_seconds DESC;


-- 3. Phân loại mức độ cảnh báo sự cố theo điều kiện
SELECT 
    run_key,
    source_system,
    object_code,
    status,
    duration_seconds,
    CASE 
        WHEN status = 'FAILED' THEN 'P1 - Lỗi đồng bộ'
        WHEN master_code IS NULL AND status = 'SUCCESS' THEN 'P2 - Thiếu master code'
        WHEN duration_seconds > 1.8 THEN 'P3 - Chạy chậm'
        ELSE 'P4 - Ổn định'
    END AS cap_do_canh_bao
FROM middleware_sync_runs
LIMIT 20;


-- 4. Thống kê tỷ lệ bản ghi bị thiếu master_code theo từng đối tượng
SELECT 
    source_system,
    object_code,
    COUNT(*) AS tong_so_luot,
    SUM(CASE WHEN master_code IS NULL THEN 1 ELSE 0 END) AS so_luong_thieu,
    ROUND(SUM(CASE WHEN master_code IS NULL THEN 1.0 ELSE 0 END) / COUNT(*) * 100, 2) AS ty_le_thieu_pct
FROM middleware_sync_runs
GROUP BY source_system, object_code;
