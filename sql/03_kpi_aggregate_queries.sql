-- ==============================================================================
-- FILE: sql/03_kpi_aggregate_queries.sql
-- MỤC TIÊU: Bộ truy vấn tổng hợp 5 chỉ số KPI cốt lõi của Vận hành đồng bộ
-- MÃ TASK: DA-BTT-17
-- KPI CỐT LÕI:
--   1. Success Rate (%) - Tỷ lệ đồng bộ thành công
--   2. Failure Rate (%) - Tỷ lệ đồng bộ thất bại
--   3. Throughput (records/sec) - Năng lượng thông lượng xử lý bản ghi/giây
--   4. Duration (giây / ms) - Thời gian thực thi trung bình & cực trị
--   5. Freshness / Latency - Độ trễ dữ liệu từ lúc phát sinh đến lúc hoàn tất
-- SINH VIÊN: Bùi Tấn Thông (2001210999) - Lớp 14DHTH09
-- ==============================================================================

-- ------------------------------------------------------------------------------
-- 1. BẢNG TỔNG HỢP KPI TOÀN DIỆN TRÊN TOÀN HỆ THỐNG
-- ------------------------------------------------------------------------------
SELECT 
    COUNT(*) AS total_sync_runs,
    SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END) AS success_runs,
    SUM(CASE WHEN status = 'FAILED' OR has_error = TRUE THEN 1 ELSE 0 END) AS failed_runs,
    ROUND(SUM(CASE WHEN status = 'SUCCESS' THEN 1.0 ELSE 0 END) / COUNT(*) * 100, 2) AS success_rate_pct,
    ROUND(SUM(CASE WHEN status = 'FAILED' OR has_error = TRUE THEN 1.0 ELSE 0 END) / COUNT(*) * 100, 2) AS failure_rate_pct,
    ROUND(AVG(duration_seconds), 4) AS avg_duration_sec,
    ROUND(MIN(duration_seconds), 4) AS min_duration_sec,
    ROUND(MAX(duration_seconds), 4) AS max_duration_sec,
    ROUND(SUM(duration_seconds), 2) AS total_duration_sec,
    -- Throughput = Số bản ghi xử lý / Tổng số giây thực thi
    ROUND(COUNT(*) / NULLIF(SUM(duration_seconds), 0), 2) AS throughput_records_per_sec
FROM middleware_sync_runs;


-- ------------------------------------------------------------------------------
-- 2. TỔNG HỢP KPI THEO TỪNG NGUỒN DỮ LIỆU (SOURCE SYSTEM: ETS vs EOS)
-- ------------------------------------------------------------------------------
SELECT 
    source_system,
    COUNT(*) AS total_runs,
    SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END) AS success_runs,
    SUM(CASE WHEN status = 'FAILED' OR has_error = TRUE THEN 1 ELSE 0 END) AS failed_runs,
    ROUND(SUM(CASE WHEN status = 'SUCCESS' THEN 1.0 ELSE 0 END) / COUNT(*) * 100, 2) AS success_rate_pct,
    ROUND(AVG(duration_seconds), 4) AS avg_duration_sec,
    ROUND(COUNT(*) / NULLIF(SUM(duration_seconds), 0), 2) AS throughput_records_per_sec
FROM middleware_sync_runs
GROUP BY source_system
ORDER BY total_runs DESC;


-- ------------------------------------------------------------------------------
-- 3. TỔNG HỢP KPI THEO TỪNG LOẠI ĐỐI TƯỢNG (OBJECT CODE: USER, TASK, PROJECT, v.v.)
-- ------------------------------------------------------------------------------
SELECT 
    object_code,
    COUNT(*) AS total_runs,
    ROUND(AVG(duration_seconds), 4) AS avg_duration_sec,
    ROUND(MIN(duration_seconds), 4) AS min_duration_sec,
    ROUND(MAX(duration_seconds), 4) AS max_duration_sec,
    ROUND(SUM(CASE WHEN status = 'SUCCESS' THEN 1.0 ELSE 0 END) / COUNT(*) * 100, 2) AS success_rate_pct,
    COUNT(DISTINCT correlation_key) AS distinct_correlations
FROM middleware_sync_runs
GROUP BY object_code
ORDER BY total_runs DESC;


-- ------------------------------------------------------------------------------
-- 4. TÍNH ĐỘ TRỄ DỮ LIỆU (DATA FRESHNESS & QUEUE LATENCY)
-- Freshness tính bằng chênh lệch thời gian giữa created_at (thời điểm bản ghi sinh ra)
-- và started_at (thời điểm middleware bắt đầu xử lý đồng bộ)
-- ------------------------------------------------------------------------------
SELECT 
    source_system,
    object_code,
    COUNT(*) AS runs_evaluated,
    -- Chênh lệch tính theo giây trong DuckDB
    ROUND(AVG(epoch(started_at) - epoch(created_at)), 2) AS avg_queue_latency_sec,
    ROUND(MAX(epoch(started_at) - epoch(created_at)), 2) AS max_queue_latency_sec,
    ROUND(MIN(epoch(started_at) - epoch(created_at)), 2) AS min_queue_latency_sec
FROM middleware_sync_runs
WHERE started_at IS NOT NULL AND created_at IS NOT NULL
GROUP BY source_system, object_code;


-- ------------------------------------------------------------------------------
-- 5. TỔNG HỢP HIỆU NĂNG THEO TỪNG BƯỚC ĐỒNG BỘ (SYNC STEPS BREAKDOWN)
-- ------------------------------------------------------------------------------
SELECT 
    name AS step_name,
    COUNT(*) AS execution_count,
    ROUND(AVG(duration_ms), 2) AS avg_duration_ms,
    MIN(duration_ms) AS min_duration_ms,
    MAX(duration_ms) AS max_duration_ms,
    SUM(CASE WHEN has_error = TRUE THEN 1 ELSE 0 END) AS step_error_count
FROM middleware_sync_steps
GROUP BY name
ORDER BY avg_duration_ms DESC;
