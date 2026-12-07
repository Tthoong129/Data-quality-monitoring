-- Truy vấn CTE kết hợp hàm DENSE_RANK()
-- Lấy top 2 lượt chạy tốn nhiều thời gian nhất của từng loại đối tượng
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
    status AS "Trạng Thái",
    started_at AS "Thời Điểm Chạy"
FROM RankedRuns
WHERE rank_in_object <= 2
ORDER BY object_code, rank_in_object;


-- Dùng hàm LAG() để tính khoảng cách thời gian giữa 2 lần chạy liên tiếp
WITH ConsecutiveRuns AS (
    SELECT 
        run_key,
        source_system,
        object_code,
        started_at,
        LAG(started_at, 1) OVER (
            PARTITION BY source_system 
            ORDER BY started_at
        ) AS prev_started_at,
        duration_seconds
    FROM middleware_sync_runs
)
SELECT 
    run_key,
    source_system,
    object_code,
    started_at,
    prev_started_at,
    duration_seconds
FROM ConsecutiveRuns
LIMIT 15;


-- Tính trung bình trượt thời gian chạy (Moving Average) qua 5 lượt gần nhất
SELECT 
    run_key,
    source_system,
    object_code,
    started_at,
    duration_seconds,
    ROUND(AVG(duration_seconds) OVER (
        PARTITION BY source_system 
        ORDER BY started_at 
        ROWS BETWEEN 5 PRECEDING AND CURRENT ROW
    ), 3) AS moving_avg_sec
FROM middleware_sync_runs
LIMIT 15;
