-- ==============================================================================
-- FILE: sql/04_join_queries.sql
-- MỤC TIÊU: Bộ truy vấn JOIN bảng, kiểm tra toàn vẹn khóa ngoại & báo cáo unmatched
-- MÃ TASK: DA-BTT-18
-- SINH VIÊN: Bùi Tấn Thông (2001210999) - Lớp 14DHTH09
-- ==============================================================================

-- ------------------------------------------------------------------------------
-- 1. INNER JOIN: Kết hợp lượt chạy (runs) với từng bước thực thi (steps)
-- Giúp phân tích chi tiết thời gian của từng bước cấu thành tổng duration của run
-- ------------------------------------------------------------------------------
SELECT 
    r.run_key,
    r.source_system,
    r.object_code,
    r.status AS run_status,
    r.duration_seconds AS total_run_duration,
    s.step_key,
    s.name AS step_name,
    s.duration_ms AS step_duration_ms,
    s.status AS step_status
FROM middleware_sync_runs r
JOIN middleware_sync_steps s ON r.run_key = s.run_key
ORDER BY r.duration_seconds DESC, s.started_at ASC
LIMIT 20;


-- ------------------------------------------------------------------------------
-- 2. LEFT JOIN & UNMATCHED REPORT: Kiểm tra tính mồ côi (Orphan Records)
-- Kiểm tra xem có run nào không có step, hoặc có step nào không thuộc về run nào không
-- ------------------------------------------------------------------------------
-- 2A. Tìm các run mồ côi (runs with zero steps)
SELECT 
    r.run_key,
    r.source_system,
    r.object_code,
    r.status
FROM middleware_sync_runs r
LEFT JOIN middleware_sync_steps s ON r.run_key = s.run_key
WHERE s.step_key IS NULL;

-- 2B. Tìm các step mồ côi (steps with no valid run)
SELECT 
    s.step_key,
    s.run_key,
    s.name
FROM middleware_sync_steps s
LEFT JOIN middleware_sync_runs r ON s.run_key = r.run_key
WHERE r.run_key IS NULL;


-- ------------------------------------------------------------------------------
-- 3. LEFT JOIN: Đối chiếu lượt chạy đồng bộ với kết quả vi phạm chất lượng dữ liệu
-- Ghép nối giữa bảng nghiệp vụ và bảng kiểm tra chất lượng (Data Quality Audit)
-- ------------------------------------------------------------------------------
SELECT 
    r.run_key,
    r.correlation_key,
    r.source_system,
    r.object_code,
    r.master_code,
    q.rule_key,
    q.field_name AS violated_field,
    CASE WHEN q.result_key IS NOT NULL THEN 'VI_PHAM_CHAT_LUONG' ELSE 'DAT_CHUAN' END AS quality_audit_status
FROM middleware_sync_runs r
LEFT JOIN middleware_quality_results q ON r.correlation_key = q.correlation_key
ORDER BY q.result_key NULLS LAST
LIMIT 25;


-- ------------------------------------------------------------------------------
-- 4. MULTI-TABLE JOIN: Báo cáo đối soát dữ liệu chi tiết 3 tầng
-- (Reconciliation Runs -> Reconciliation Details -> Field Diffs)
-- ------------------------------------------------------------------------------
SELECT 
    rec.recon_run_key,
    rec.bridge_code,
    rec.object_code,
    rec.status AS recon_status,
    rec.source_count,
    rec.target_count,
    (rec.source_count - rec.target_count) AS count_difference,
    d.source_record_key,
    d.mismatch_type,
    f.source_field,
    f.target_field
FROM middleware_reconciliation_runs rec
JOIN middleware_reconciliation_details d ON rec.recon_run_key = d.recon_run_key
LEFT JOIN middleware_reconciliation_field_diffs f ON d.detail_key = f.detail_key
ORDER BY rec.recon_run_key, d.source_record_key
LIMIT 20;
