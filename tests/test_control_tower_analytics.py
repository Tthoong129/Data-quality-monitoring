"""Automated Test Suite & UAT Verification for Middleware Control Tower Analytics.
Tasks: DA-BTT-39 (UAT Report with 10 Test Cases) & Integrity Checks.
Author: Bui Tan Thong (2001230938) - Class 14DHTH09
"""
import os
import duckdb
import pytest

DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
DUCKDB_PATH = os.path.join(DATA_DIR, "control_tower.duckdb")


@pytest.fixture(scope="module")
def con():
    """Connect to local DuckDB if populated; otherwise load clean masked CSVs into memory."""
    connection = None
    if os.path.exists(DUCKDB_PATH):
        candidate = duckdb.connect(DUCKDB_PATH, read_only=True)
        if candidate.execute("SHOW TABLES").fetchall():
            connection = candidate
        else:
            candidate.close()
    if connection is None:
        connection = duckdb.connect(":memory:")
        connection.execute(f"CREATE TABLE Fact_SyncRuns AS SELECT * FROM read_csv_auto('{os.path.join(DATA_DIR, 'Fact_SyncRuns.csv')}')")
        connection.execute(f"CREATE TABLE Fact_Reconciliation AS SELECT * FROM read_csv_auto('{os.path.join(DATA_DIR, 'Fact_Reconciliation.csv')}')")
        connection.execute(f"CREATE TABLE Dim_Date AS SELECT * FROM read_csv_auto('{os.path.join(DATA_DIR, 'Dim_Date.csv')}')")
        connection.execute(f"CREATE TABLE Dim_Object AS SELECT * FROM read_csv_auto('{os.path.join(DATA_DIR, 'Dim_Object.csv')}')")
        connection.execute(f"CREATE TABLE Dim_SourceSystem AS SELECT * FROM read_csv_auto('{os.path.join(DATA_DIR, 'Dim_SourceSystem.csv')}')")
        connection.execute(f"CREATE TABLE recon_field_diffs AS SELECT * FROM read_csv_auto('{os.path.join(DATA_DIR, 'recon_field_diffs.csv')}')")
        connection.execute("""
            CREATE VIEW middleware_sync_runs AS
            SELECT f.*, s.source_code AS source_system, o.object_code
            FROM Fact_SyncRuns f
            LEFT JOIN Dim_SourceSystem s ON f.source_key = s.source_key
            LEFT JOIN Dim_Object o ON f.object_key = o.object_key
        """)
        connection.execute("CREATE VIEW middleware_reconciliation_details AS SELECT * FROM Fact_Reconciliation")
    yield connection
    connection.close()


def test_01_duckdb_tables_loaded(con):
    """TC_01: Kiểm tra nạp đủ các bảng mô hình dữ liệu vào DuckDB."""
    tables = [t[0] for t in con.execute("SHOW TABLES").fetchall()]
    for required in ("Fact_SyncRuns", "Fact_Reconciliation", "Dim_Date", "Dim_Object", "Dim_SourceSystem"):
        assert required in tables


def test_02_total_sync_runs(con):
    """TC_02: Kiểm tra tổng số lượt đồng bộ đạt đúng 1,131 bản ghi."""
    count = con.execute("SELECT COUNT(*) FROM middleware_sync_runs").fetchone()[0]
    assert count == 1131


def test_03_kpi_success_rate(con):
    """TC_03: Kiểm tra tỷ lệ thành công đạt 99.91% (1,130 thành công / 1 lỗi)."""
    res = con.execute("""
        SELECT
            SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END) AS success_cnt,
            SUM(CASE WHEN status = 'FAILED' OR has_error = TRUE THEN 1 ELSE 0 END) AS failed_cnt
        FROM middleware_sync_runs
    """).fetchone()
    assert res[0] == 1130
    assert res[1] == 1


def test_04_failed_run_diagnosis(con):
    """TC_04: Điều tra định danh và đối tượng của lượt chạy thất bại duy nhất."""
    res = con.execute("""
        SELECT run_key, source_system, object_code, status, has_error
        FROM middleware_sync_runs
        WHERE status = 'FAILED'
    """).fetchone()
    assert res[0] == "run_6cc528846c9a2e87"
    assert res[1] == "EOS"
    assert res[2] == "USER"
    assert bool(res[4]) is True


def test_05_reconciliation_mismatches(con):
    """TC_05: Kiểm tra tổng số bản ghi lệch đối soát là 154 bản ghi."""
    count = con.execute("SELECT COUNT(*) FROM middleware_reconciliation_details").fetchone()[0]
    assert count == 154


def test_06_phone_drift_dominance(con):
    """TC_06: Kiểm tra trường phone chiếm đa số sai lệch (152 / 158 lượt diff)."""
    tables = [t[0] for t in con.execute("SHOW TABLES").fetchall()]
    if "middleware_reconciliation_field_diffs" in tables:
        phone_diffs = con.execute(
            "SELECT COUNT(*) FROM middleware_reconciliation_field_diffs WHERE source_field = 'phone'"
        ).fetchone()[0]
    else:
        phone_diffs = con.execute(
            "SELECT diff_count FROM recon_field_diffs WHERE source_field = 'phone'"
        ).fetchone()[0]
    assert phone_diffs == 152


def test_07_data_quality_rules(con):
    """TC_07: Đảm bảo không có vi phạm ở các quy tắc chất lượng cốt lõi."""
    dup_runs = con.execute("SELECT COUNT(*) - COUNT(DISTINCT run_key) FROM middleware_sync_runs").fetchone()[0]
    assert dup_runs == 0
    null_corr = con.execute("SELECT COUNT(*) FROM middleware_sync_runs WHERE correlation_key IS NULL").fetchone()[0]
    assert null_corr == 0


def test_08_star_schema_facts_and_dims(con):
    """TC_08: Kiểm tra tính toàn vẹn của mô hình Star Schema."""
    fact_count = con.execute("SELECT COUNT(*) FROM Fact_SyncRuns").fetchone()[0]
    assert fact_count == 1131
    src_dim_count = con.execute("SELECT COUNT(*) FROM Dim_SourceSystem").fetchone()[0]
    assert src_dim_count >= 2
    obj_dim_count = con.execute("SELECT COUNT(*) FROM Dim_Object").fetchone()[0]
    assert obj_dim_count >= 6


def test_09_date_dimension_integrity(con):
    """TC_09: Kiểm tra bảng Dim_Date liên tục 365 ngày không có giá trị khuyết thiếu."""
    date_count = con.execute("SELECT COUNT(*) FROM Dim_Date").fetchone()[0]
    assert date_count == 365
    null_dates = con.execute("SELECT COUNT(*) FROM Dim_Date WHERE date_key IS NULL").fetchone()[0]
    assert null_dates == 0


def test_10_sla_duration_benchmark(con):
    """TC_10: Kiểm tra thời gian thực thi trung bình tuân thủ SLA (< 1.0 giây)."""
    avg_dur = con.execute("SELECT AVG(duration_seconds) FROM middleware_sync_runs").fetchone()[0]
    assert avg_dur < 1.0
