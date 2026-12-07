-- 1. Bảng lưu trữ nhật ký các lượt chạy đồng bộ Middleware
CREATE TABLE IF NOT EXISTS middleware_sync_runs (
    run_key VARCHAR(64) PRIMARY KEY,
    correlation_key VARCHAR(64) NOT NULL,
    source_system VARCHAR(32) NOT NULL,
    object_code VARCHAR(32) NOT NULL,
    source_record_key VARCHAR(64),
    status VARCHAR(20) NOT NULL,
    master_code VARCHAR(64),
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    created_at TIMESTAMP,
    duration_seconds DOUBLE,
    has_error BOOLEAN
);

-- 2. Bảng lưu vết chi tiết từng bước con trong một lượt chạy
CREATE TABLE IF NOT EXISTS middleware_sync_steps (
    step_key VARCHAR(64) PRIMARY KEY,
    run_key VARCHAR(64) NOT NULL,
    name VARCHAR(64) NOT NULL,
    status VARCHAR(20) NOT NULL,
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    duration_ms BIGINT,
    has_error BOOLEAN
);

-- 3. Bảng nhật ký đồng bộ phía DataHub
CREATE TABLE IF NOT EXISTS datahub_sync_logs (
    sync_key VARCHAR(64) PRIMARY KEY,
    source_system VARCHAR(32) NOT NULL,
    source_object VARCHAR(32) NOT NULL,
    target_object VARCHAR(32) NOT NULL,
    operation VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL,
    duration_ms BIGINT,
    started_at TIMESTAMP,
    finished_at TIMESTAMP,
    has_error BOOLEAN
);

-- 4. Bảng danh mục quy tắc kiểm soát chất lượng dữ liệu
CREATE TABLE IF NOT EXISTS middleware_quality_rules (
    rule_key VARCHAR(64) PRIMARY KEY,
    object_code VARCHAR(32) NOT NULL,
    field_name VARCHAR(64) NOT NULL,
    rule_type VARCHAR(32) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    active BOOLEAN
);
