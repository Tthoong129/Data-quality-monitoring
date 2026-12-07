# PHÂN TÍCH VÀ GIÁM SÁT DỮ LIỆU ĐỒNG BỘ TRÊN NỀN TẢNG QUẢN LÝ HỌC TẬP
## Data Quality Monitoring & Middleware Sync Analytics

- **Sinh viên thực hiện:** Bùi Tấn Thông — MSSV: `2001230938` — Lớp: `14DHTH09`
- **Trường:** Đại học Công Thương TP. Hồ Chí Minh (HUIT) — Khoa Công nghệ Thông tin
- **Giảng viên hướng dẫn:** PGS.TS. Vũ Thanh Nguyên & ThS. Trần Đình Toàn
- **Đơn vị thực tập:** Công ty Cổ phần Giải pháp Công nghệ Giáo dục ETECHS
- **Người hướng dẫn doanh nghiệp:** Anh Lê Đức Tín
- **Vai trò:** Thực tập sinh Phân tích dữ liệu (Data Analyst) — Phân hệ vận hành đồng bộ & chất lượng dữ liệu

---

## 1. Lộ trình thực tập (12 tuần)

| Giai đoạn | Nội dung thực hiện chính | Thành phần trong Repo |
|---|---|---|
| **Tuần 1 – 2** | Khảo sát hệ thống ETS / EOS / DataHub, lập từ điển 5 KPI cốt lõi, kiểm kê 10 bảng dữ liệu & phân loại PII, kiểm thử Swagger API | `docs/01_*`, `docs/02_*`, `docs/03_*`, `scripts/run_swagger_api.py` |
| **Tuần 3** | Làm sạch dữ liệu log, chuẩn hóa kiểu thời gian và xử lý giá trị rỗng bằng Power Query (M-Code) | `powerbi/02_power_query_m_code.m`, `data/` |
| **Tuần 4 – 5** | Thiết kế DDL và thực thi truy vấn lọc lỗi, tổng hợp KPI, `LEFT JOIN`, CTE & Window Functions trên PostgreSQL / DuckDB | `sql/`, `scripts/run_sql_week4.py`, `scripts/run_sql_week5.py` |
| **Tuần 6** | Phân tích khám phá dữ liệu (EDA), phát hiện phiên chạy chậm bằng IQR và đánh giá 12 quy tắc chất lượng dữ liệu | `src/eda_statistics.py`, `src/data_quality.py`, `reports/figures/` |
| **Tuần 7** | Đối soát sai lệch dữ liệu giữa EOS và DataHub (154 bản ghi lệch), kiểm định giả thuyết độ ổn định | `src/reconciliation_analyzer.py`, `src/insights_generator.py` |
| **Tuần 8** | Xây dựng mô hình Star Schema (`Fact_SyncRuns`, `Dim_Date`, `Dim_SourceSystem`, `Dim_Object`) và danh mục thước đo DAX (`_Measures`) | `src/date_dimension.py`, `src/star_schema_builder.py`, `powerbi/` |
| **Tuần 9 – 10** | Xây dựng báo cáo Power BI 3 trang (Tổng quan, Chi tiết Drill-through, Chất lượng & Đối soát), Dashboard Streamlit và 10 ca kiểm thử tự động UAT | `powerbi/Trang1.pbip`, `app/app.py`, `tests/test_control_tower_analytics.py` |
| **Tuần 11 – 12** | Tiếp tục giám sát dữ liệu đồng bộ phát sinh, mở rộng đối soát sang bảng hồ sơ / nhân sự / dự án và hoàn thiện báo cáo theo góp ý doanh nghiệp | `docs/06_OPERATION_MANUAL_AND_HANDOVER.md` |

---

## 2. Cấu trúc thư mục dự án

```text
project/
├── data/                 # Dữ liệu Star Schema & tổng hợp đã che mờ PII (CSV/Excel)
├── sql/                  # 8 tệp SQL (DDL, lọc lỗi, KPI, JOIN, Window/CTE, PostgreSQL/DuckDB)
├── src/                  # Module Python: ETL DB, EDA IQR, Data Quality, Reconciliation, Star Schema
├── scripts/              # Script chạy SQL tuần 4-5, Swagger API demo, sinh biểu đồ & lập lịch ETL
├── powerbi/              # Dự án Power BI (.pbip / .pbix), M-Code Power Query, DAX Catalog & Theme
├── app/                  # Dashboard tương tác Streamlit (app.py)
├── reports/              # Báo cáo phân tích & biểu đồ minh chứng (figures/)
├── docs/                 # Tài liệu đặc tả bài toán, từ điển KPI, kiểm kê PII, UAT & vận hành
└── tests/                # Bộ 10 kiểm thử tự động UAT bằng Pytest (10/10 Passed)
```

> **Lưu ý bảo mật:** Toàn bộ dữ liệu thô nội bộ (`Private_DATA/`, `training_data_*`) và tệp cơ sở dữ liệu nhị phân (`.duckdb`, `.sqlite`) đã được loại trừ qua `.gitignore` nhằm bảo vệ thông tin cá nhân (PII).

---

## 3. Hướng dẫn chạy nhanh (Quick Start)

### 3.1. Cài đặt thư viện
```bash
pip install -r requirements.txt
```

### 3.2. Khởi tạo cơ sở dữ liệu & mô hình Star Schema
```bash
python src/db_manager.py
python src/date_dimension.py
python src/star_schema_builder.py
```

### 3.3. Chạy phân tích EDA, kiểm tra chất lượng & đối soát
```bash
python src/eda_statistics.py
python src/data_quality.py
python src/reconciliation_analyzer.py
python src/insights_generator.py
```

### 3.4. Chạy kiểm thử tự động UAT (Pytest)
```bash
pytest -v tests/test_control_tower_analytics.py
```

### 3.5. Khởi chạy Dashboard Streamlit
```bash
streamlit run app/app.py
```
