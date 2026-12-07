-- ============================================================================
-- TUẦN 5: TRUY VẤN TỔNG HỢP KPI, JOIN KIỂM TRA DỮ LIỆU & CTE / WINDOW FUNCTION
-- (Bôi đen từng câu lệnh và bấm F5 trong pgAdmin 4 để xem kết quả và chụp hình)
-- ============================================================================

-- 1. (DA-BTT-17) Tính các chỉ số KPI vận hành cốt lõi theo từng hệ thống nguồn
SELECT 
    source_system AS "Hệ Thống",
    COUNT(*) AS "Tổng Lượt Chạy",
    SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END) AS "Thành Công",
    SUM(CASE WHEN status = 'FAILED' OR has_error = TRUE THEN 1 ELSE 0 END) AS "Thất Bại",
    ROUND(SUM(CASE WHEN status = 'SUCCESS' THEN 1.0 ELSE 0 END) / COUNT(*) * 100, 2) AS "Tỷ Lệ Thành Công (%)",
    ROUND(AVG(duration_seconds), 3) AS "Thời Gian TB (s)"
FROM middleware_sync_runs
GROUP BY source_system;


-- 2. (DA-BTT-19) Dùng CTE và Window Function xếp hạng lượt chạy chậm theo đối tượng
WITH RankedRuns AS (
    SELECT 
        run_key,
        source_system,
        object_code,
        status,
        duration_seconds,
        started_at,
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
    status AS "Trạng Thái"
FROM RankedRuns
WHERE rank_in_object <= 2
ORDER BY object_code, rank_in_object;


-- 3. (DA-BTT-18) Tạo bảng bước chi tiết và dùng LEFT JOIN kiểm tra bản ghi mồ côi
DROP TABLE IF EXISTS middleware_sync_steps;
CREATE TABLE middleware_sync_steps (
    step_key VARCHAR(50) PRIMARY KEY,
    run_key VARCHAR(50) NOT NULL,
    step_name VARCHAR(50) NOT NULL,
    status VARCHAR(20) NOT NULL,
    duration_ms INT
);

INSERT INTO middleware_sync_steps VALUES
('step_01', 'run_01_task_01', 'FETCH_EOS', 'SUCCESS', 120),
('step_02', 'run_01_task_01', 'TRANSFORM', 'SUCCESS', 85),
('step_03', 'run_01_task_01', 'UPSERT_DATAHUB', 'SUCCESS', 241),
('step_04', 'run_08_slow_ets', 'FETCH_ETS', 'SUCCESS', 1450),
('step_05', 'run_08_slow_ets', 'UPSERT_DATAHUB', 'SUCCESS', 472);

-- Kiểm tra các bước chi tiết bị mất liên kết với bảng cha (kỳ vọng trả về 0 dòng)
SELECT 
    s.step_key AS "Mã Bước",
    s.run_key AS "Mã Lượt Chạy",
    s.step_name AS "Tên Bước",
    s.status AS "Trạng Thái Bước",
    r.source_system AS "Hệ Thống Nguồn"
FROM middleware_sync_steps s
LEFT JOIN middleware_sync_runs r ON s.run_key = r.run_key
ORDER BY s.step_key;
