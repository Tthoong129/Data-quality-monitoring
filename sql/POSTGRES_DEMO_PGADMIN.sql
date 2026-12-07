-- 1. Tạo bảng lưu trữ nhật ký đồng bộ Middleware
DROP TABLE IF EXISTS middleware_sync_runs;
CREATE TABLE middleware_sync_runs (
    run_key VARCHAR(50) PRIMARY KEY,
    source_system VARCHAR(20) NOT NULL,
    object_code VARCHAR(50) NOT NULL,
    status VARCHAR(20) NOT NULL,
    duration_seconds NUMERIC(8,3) NOT NULL,
    started_at TIMESTAMP NOT NULL,
    has_error BOOLEAN DEFAULT FALSE
);

-- 2. Nạp dữ liệu nhật ký đồng bộ vận hành (Tuần 4 - Tháng 10/2026)
INSERT INTO middleware_sync_runs (run_key, source_system, object_code, status, duration_seconds, started_at, has_error) VALUES
('run_01_task_01', 'EOS', 'TASK', 'SUCCESS', 0.446, '2026-10-15 08:15:22', FALSE),
('run_02_task_02', 'EOS', 'TASK', 'SUCCESS', 0.512, '2026-10-15 08:16:01', FALSE),
('run_03_proj_01', 'EOS', 'PROJECT_MEMBER', 'SUCCESS', 0.318, '2026-10-15 08:20:15', FALSE),
('run_04_user_01', 'EOS', 'USER', 'SUCCESS', 0.482, '2026-10-15 08:25:40', FALSE),
('run_05_prof_01', 'EOS', 'PROFILE', 'SUCCESS', 0.359, '2026-10-15 08:30:11', FALSE),
('run_06_empl_01', 'EOS', 'EMPLOYEE', 'SUCCESS', 0.351, '2026-10-15 08:35:00', FALSE),
('run_07_user_ets', 'ETS', 'USER', 'SUCCESS', 0.985, '2026-10-15 08:40:12', FALSE),
('run_08_slow_ets', 'ETS', 'USER', 'SUCCESS', 1.922, '2026-10-15 08:45:33', FALSE),
('run_09_fail_eos', 'EOS', 'USER', 'FAILED', 0.274, '2026-10-15 08:50:00', TRUE),
('run_10_task_03', 'EOS', 'TASK', 'SUCCESS', 0.380, '2026-10-15 08:55:10', FALSE);

-- 3. Truy vấn gom nhóm, tính thời gian trung bình và phân loại cảnh báo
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
