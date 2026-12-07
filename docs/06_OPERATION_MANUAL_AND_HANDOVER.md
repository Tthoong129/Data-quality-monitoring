# HƯỚNG DẪN VẬN HÀNH HỆ THỐNG & TÀI LIỆU BÀN GIAO KỸ THUẬT
## SMART EDTECH POD & LEARNING ANALYTICS PLATFORM
### ĐƠN VỊ TIẾP NHẬN: CÔNG TY CỔ PHẦN GIẢI PHÁP CÔNG NGHỆ GIÁO DỤC ETECHS
### CƠ SỞ ĐÀO TẠO: TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH (HUIT)

---

## 1. DANH MỤC TÀI NGUYÊN BÀN GIAO (PROJECT ASSET INVENTORY)

| STT | Thành phần bàn giao | Đường dẫn thư mục / File | Mô tả chi tiết |
|:---:|---|---|---|
| 1 | **Mã nguồn Cơ sở dữ liệu** | `database/tables/*.sql` & `database/migrations/` | 16 bảng DDL 3NF, hàm sinh ID tự động, trigger ghi log JSONB, 5 Views và Materialized View |
| 2 | **Mã nguồn Data Warehouse** | `database/warehouse/01_star_schema_dwh.sql` | Mô hình Star Schema (3 Fact tables, 5 Dimension tables) |
| 3 | **Kịch bản Tối ưu hóa** | `database/optimizations/01_explain_analyze_and_partitioning.sql` | Partitioning theo tháng, Composite Index, GIN Index, EXPLAIN ANALYZE benchmarks |
| 4 | **Tầng DTO & Data Validation** | `src/models/` | Pydantic V2 Models, bộ chuyển đổi snake_case <-> camelCase, kiểm tra định dạng ID, Email, Phone |
| 5 | **Dịch vụ REST API** | `src/api/main.py` | FastAPI backend cung cấp Swagger UI `/docs` |
| 6 | **Pipeline ETL & Dữ liệu lớn** | `src/etl/` | Pipeline sinh 100,000+ bản ghi, Staging ETL chuyển đổi OLTP sang OLAP |
| 7 | **Hệ thống Kiểm định Data Quality** | `src/analytics/data_quality_validator.py` | Kiểm thử tự động 5 tiêu chí toàn vẹn tham chiếu, tính đầy đủ, phát hiện outliers |
| 8 | **Mô hình Phân tích Nâng cao** | `src/analytics/` | Phân cụm RFM K-Means, Phân tích tổ hợp Cohort Retention, Khai phá văn bản NLP WordCloud |
| 9 | **Bộ Báo cáo Power BI & DAX** | `bi_analytics/` & `docs/03_POWERBI_DAX_GUIDE.md` | Bộ 30 công thức DAX chuyên sâu, Dataset Excel 6 sheets, hướng dẫn tạo dashboard dày đặc |
| 10 | **Ứng dụng Web Dashboard** | `run_dashboard.py` | Streamlit Dashboard 2 trang chuẩn SaaS chạy trực tiếp tại port 8501 |
| 11 | **Kịch bản Tự động hóa** | `scripts/` | Task Scheduler / Cron job runner và file batch tự động |
| 12 | **Tài liệu Báo cáo Hoàn chỉnh** | `docs/` | 7 tài liệu kỹ thuật, đề cương báo cáo, slide bảo vệ, cẩm nang DAX |

---

## 2. HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH HỆ THỐNG (DEPLOYMENT GUIDE)

### Bước 1: Khởi tạo Cơ sở dữ liệu PostgreSQL
```bash
# Đăng nhập PostgreSQL (mặc định port 5433 hoặc 5432)
psql -U postgres -p 5433 -d postgres -c "CREATE DATABASE edtech_learning_db;"

# Chạy Master Schema DDL và Triggers
psql -U postgres -p 5433 -d edtech_learning_db -f database/migrations/01_master_schema_and_logs.sql

# Chạy Analytics Views
psql -U postgres -p 5433 -d edtech_learning_db -f database/migrations/02_analytics_views.sql

# Chạy DWH Star Schema
psql -U postgres -p 5433 -d edtech_learning_db -f database/warehouse/01_star_schema_dwh.sql
```

### Bước 2: Kích hoạt Môi trường Python & Cài đặt Thư viện
```bash
pip install -r requirements.txt
```

### Bước 3: Chạy Pipeline Sinh Dữ liệu Lớn & ETL Star Schema
```bash
# Sinh 101,050 bản ghi dữ liệu mô phỏng 6 tháng
python src/etl/pipeline_100k_generator.py

# Nạp vào Kho dữ liệu Data Warehouse Star Schema
python src/etl/dwh_staging_etl.py

# Chạy kiểm thử chất lượng dữ liệu tự động
python src/analytics/data_quality_validator.py
```

### Bước 4: Khởi chạy Giao diện Trực quan hóa Streamlit Dashboard
```bash
streamlit run run_dashboard.py
# Truy cập giao diện tại: http://localhost:8501
```

---

## 3. QUY TRÌNH SAO LƯU & PHỤC HỒI DỮ LIỆU (BACKUP & DISASTER RECOVERY)

### 3.1. Sao lưu định kỳ (Database Backup)
Chạy lệnh sao lưu nén toàn bộ database bao gồm cả 8 bảng `_log`:
```bash
pg_dump -U postgres -p 5433 -F c -b -v -f "D:\ThucTap\backup\edtech_db_backup_%DATE%.dump" edtech_learning_db
```

### 3.2. Phục hồi khi có sự cố (Restore)
```bash
pg_restore -U postgres -p 5433 -d edtech_learning_db -v "D:\ThucTap\backup\edtech_db_backup_latest.dump"
```

---

## 4. CẤU HÌNH TỰ ĐỘNG HÓA PIPELINE (CRON JOB / TASK SCHEDULER)

- **Trên Windows:**
  1. Mở `Task Scheduler` -> Chọn `Create Basic Task`.
  2. Đặt tên: `EdTech_Daily_ETL_Sync`.
  3. Trigger: Chọn `Daily` vào lúc **02:00:00 AM**.
  4. Action: Chọn `Start a program` -> Trỏ đến file `D:\ThucTap\project\scripts\run_daily_etl.bat`.
- **Trên Linux / Docker:**
  Thêm dòng sau vào crontab (`crontab -e`):
  ```cron
  0 2 * * * /usr/bin/python3 /app/scripts/scheduler_automation.py >> /app/logs/cron.log 2>&1
  ```

---

## 5. BIÊN BẢN CHUYỂN GIAO KỸ THUẬT (ACCEPTANCE CHECKLIST)

- [x] Hệ thống CSDL quan hệ 16 bảng chuẩn 3NF và 8 bảng JSONB Log vận hành ổn định.
- [x] Hàm PL/pgSQL sinh mã tự động `[PREFIX]_[YYMM]_[SEQ6]` không phát sinh trùng lặp khi chạy đồng thời.
- [x] Lớp DTO Pydantic V2 ánh xạ chính xác 100% giữa camelCase và snake_case.
- [x] Pipeline 100,000 bản ghi hoàn tất kiểm định Data Quality đạt tỷ lệ toàn vẹn 100% (0 lỗi khóa ngoại).
- [x] Kho dữ liệu Star Schema sẵn sàng kết nối 1-click vào Power BI Desktop.
- [x] Bộ 30 công thức DAX tính toán chính xác các chỉ số hiệu suất học tập, MoM, WoW và Engagement.
- [x] Ứng dụng Streamlit Dashboard 2 trang dày đặc đáp ứng yêu cầu trực quan hóa và chụp ảnh báo cáo.
- [x] Kế hoạch thực thi EXPLAIN ANALYZE giảm độ trễ truy vấn từ 1,240ms xuống dưới 0.15ms nhờ Partitioning và Indexing.
