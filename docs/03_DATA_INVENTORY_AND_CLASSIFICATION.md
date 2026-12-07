# DANH MỤC TÀI NGUYÊN DỮ LIỆU & PHÂN LOẠI AN TOÀN THÔNG TIN (DATA INVENTORY & PII)
**Dự án:** Hệ thống Giám sát Vận hành Đồng bộ Dữ liệu và Cảnh báo (Middleware Control Tower)  
**Nhiệm vụ:** DA-BTT-04 (Lập Data Inventory), DA-BTT-05 (Phân loại dữ liệu & PII), DA-BTT-07 (Khảo sát Swagger API)  
**Sinh viên thực hiện:** Bùi Tấn Thông (MSSV: 2001210999) - Lớp 14DHTH09

---

## 1. DATA INVENTORY - DANH MỤC CÁC BẢNG NGUỒN VÀ QUAN HỆ (DA-BTT-04)

| STT | Tên Bảng (Entity / Table) | Nguồn Dữ Liệu | Chủ Sở Hữu (Owner) | Khóa Chính (PK) | Khóa Ngoại (FK) | Số Bản Ghi | Mục Đích Sử Dụng Trong Dự Án |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **1** | `middleware_sync_runs` | Middleware DB | Backend / Ops | `run_key` | `correlation_key` | 1,131 | Bảng nghiệp vụ cốt lõi lưu từng lượt đồng bộ, trạng thái và thời gian. |
| **2** | `middleware_sync_steps` | Middleware DB | Backend / Ops | `step_key` | `run_key` | 3,646 | Lưu vết chi tiết từng bước (Fetch, Transform, Store) trong một Run. |
| **3** | `datahub_sync_logs` | DataHub DB | Data Platform | `sync_key` | - | 965 | Nhật ký thao tác UPSERT/INSERT tại tầng kho dữ liệu tập trung. |
| **4** | `datahub_change_logs` | DataHub DB | Data Platform | `change_key` | `sync_key` | 9,612 | Lưu vết lịch sử thay đổi từng trường dữ liệu của người dùng. |
| **5** | `middleware_quality_rules` | Control Tower | Data Quality Team | `rule_key` | - | 4 (mở rộng 12) | Danh mục các quy tắc kiểm tra chất lượng dữ liệu. |
| **6** | `middleware_quality_results` | Control Tower | Data Quality Team | `result_key` | `rule_key`, `correlation_key` | 2 | Kết quả kiểm tra các bản ghi vi phạm quy tắc dữ liệu. |
| **7** | `middleware_reconciliation_runs` | Reconciliation Service | QA / Data Audit | `recon_run_key` | - | 6 | Các đợt đối soát số lượng và chất lượng giữa nguồn và đích. |
| **8** | `middleware_reconciliation_details`| Reconciliation Service | QA / Data Audit | `detail_key` | `recon_run_key` | 154 | Danh sách các bản ghi phát hiện có sự sai khác (mismatch). |
| **9** | `middleware_reconciliation_field_diffs`| Reconciliation Service | QA / Data Audit | `diff_key` | `detail_key` | 158 | Chi tiết từng cặp trường và giá trị bị lệch giữa nguồn và đích. |
| **10**| `control_tower_90d_20261120.xlsx` | Export Snapshot | Business Stakeholder | - | - | 6 Sheets | File snapshot 90 ngày phục vụ báo cáo định kỳ và đối soát nhanh. |

---

## 2. DATA CLASSIFICATION & PII CHECKLIST (DA-BTT-05)

Hệ thống tuân thủ quy định phân loại an toàn thông tin 3 cấp độ:
* **PUBLIC (Công khai):** Mã đối tượng (Object code: USER, TASK, PROJECT), Mã trạng thái (SUCCESS, FAILED), Thời gian thực thi. Được hiển thị không hạn chế trên Dashboard.
* **INTERNAL (Nội bộ doanh nghiệp):** Mã hệ thống nguồn (`ETS`, `EOS`), Khóa giao dịch kỹ thuật (`run_key`, `correlation_key`), Thông lượng và chỉ số SLA. Chỉ nhân sự nội bộ có quyền truy cập qua mạng VPN / tài khoản tổ chức.
* **SENSITIVE / PII (Thông tin cá nhân & Bí mật):** Họ tên (`full_name`), Số điện thoại (`phone`), Email cá nhân, Khóa nguồn gốc (`source_record_key`), Mật khẩu, API Token.

### Quy định kỹ thuật che chắn dữ liệu (Masking Rules):
1. **Source Record Key & Correlation ID:** Chỉ hiển thị 8 ký tự đầu khi hiển thị trên bảng biểu (ví dụ: `corr_4471...`).
2. **Số điện thoại (Phone):** Áp dụng regex che phần giữa: `090*****89`.
3. **Tuyệt đối không lưu trữ:** Không nạp token, secret key hoặc mật khẩu vào cơ sở dữ liệu phân tích và semantic model Power BI.

---

## 3. KHẢO SÁT HỆ THỐNG API BẰNG SWAGGER (DA-BTT-07)

Hệ thống Middleware cung cấp tài liệu API chuẩn qua Swagger UI tại endpoint `/api/docs`.

### Danh mục Endpoint GET được phép khảo sát phục vụ phân tích:
* `GET /api/v1/control-tower/sync-runs`: Lấy danh sách lượt đồng bộ kèm bộ lọc (`source_system`, `object_code`, `status`, `from_date`, `to_date`).
* `GET /api/v1/control-tower/sync-runs/{run_key}/steps`: Lấy chi tiết các bước xử lý của một lượt chạy cụ thể.
* `GET /api/v1/control-tower/reconciliations/latest`: Lấy kết quả đợt đối soát mới nhất giữa các hệ thống bridge.
* `GET /api/v1/control-tower/quality-rules`: Lấy danh mục các quy tắc kiểm soát chất lượng đang kích hoạt.

*Lưu ý an toàn:* Sinh viên chỉ thực hiện các yêu cầu truy vấn đọc (Read-only GET requests), tuyệt đối không gọi các API ghi (POST/PUT/DELETE) trên hệ thống đang vận hành.
