# BÀI TOÁN NGHIỆP VỤ & TẬP YÊU CẦU BÁO CÁO (PROBLEM STATEMENT & REQUIREMENTS)
**Dự án:** Hệ thống Giám sát Vận hành Đồng bộ Dữ liệu và Cảnh báo (Middleware Control Tower)  
**Nhiệm vụ:** DA-BTT-01 (Khảo sát bài toán nghiệp vụ) & DA-BTT-02 (Thu thập yêu cầu báo cáo)  
**Sinh viên thực hiện:** Bùi Tấn Thông (MSSV: 2001210999) - Lớp 14DHTH09 - Trường ĐH Công Thương TP.HCM (HUIT)  
**Đơn vị thực tập:** Công ty Cổ phần Giải pháp Công nghệ Giáo dục ETECHS  
**Người hướng dẫn doanh nghiệp:** Anh Lê Đức Tín

---

## 1. BÀI TOÁN NGHIỆP VỤ (PROBLEM STATEMENT - DA-BTT-01)

### 1.1. Bối cảnh hệ thống
Trong hệ sinh thái chuyển đổi số của Công ty ETECHS, dữ liệu vận hành phân tán qua nhiều hệ thống độc lập:
* **ETS (ETS Dev Gateway):** Nền tảng học tập số, quản lý người học và tiến độ đào tạo.
* **EOS (EOS Operation System):** Hệ thống điều hành doanh nghiệp, nhân sự, dự án và phân công nhiệm vụ.
* **DataHub (Central Data Platform):** Kho dữ liệu tập trung lưu trữ hồ sơ tích hợp (Unified Profile & Operations).

Để liên thông dữ liệu giữa các nền tảng này, một phân hệ **Middleware** đóng vai trò là "Cầu nối dữ liệu" (Data Bridge) thực hiện các tiến trình tích hợp (ETL/ELT), chuyển đổi schema và đồng bộ hai chiều.

### 1.2. Vấn đề thực tế phát sinh (Pain Points)
1. **Thiếu khả năng quan sát thời gian thực (Lack of Observability):** Đội ngũ vận hành không nắm được tức thời tình trạng các tiến trình đồng bộ, không biết có bao nhiêu bản ghi bị nghẽn trong hàng đợi hoặc thất bại.
2. **Khó khăn trong truy vết lỗi (Troubleshooting Latency):** Khi một bản ghi (ví dụ: User hoặc Task) không đồng bộ thành công, kỹ sư phải mất hàng giờ tra cứu thủ công qua file log thô dạng text hoặc bảng log cơ sở dữ liệu.
3. **Hiện tượng sai lệch đối soát (Reconciliation Drift):** Sau các đợt đồng bộ, số lượng bản ghi hoặc giá trị các trường (như số điện thoại, trạng thái) giữa hệ sinh thái nguồn và đích có sự sai khác mà không rõ nguyên nhân.

### 1.3. Mục tiêu của phân hệ Vận hành đồng bộ và cảnh báo
Xây dựng một **Trung tâm Điều hành Dữ liệu (Middleware Control Tower)** với vai trò:
* Thu thập, chuẩn hóa và tổng hợp toàn bộ nhật ký đồng bộ (Sync Runs, Sync Steps, Change Logs).
* Đo lường 5 chỉ số KPI cốt lõi: Tỷ lệ thành công (Success Rate), Tỷ lệ lỗi (Failure Rate), Thông lượng (Throughput), Thời gian thực thi (Duration) và Độ trễ dữ liệu (Freshness).
* Cung cấp khả năng phân tích đa chiều (theo Nguồn, Đối tượng, Thời gian) và cơ chế Drill-through truy vết chi tiết từng bước mà không làm lộ lọt thông tin cá nhân (PII Protection).

---

## 2. BIÊN BẢN YÊU CẦU & TIÊU CHÍ NGHIỆM THU (REQUIREMENTS & ACCEPTANCE CRITERIA - DA-BTT-02)

### 2.1. Đối tượng sử dụng và câu hỏi nghiệp vụ cần giải quyết
* **Ban Giám đốc & Trưởng bộ phận:** 
  - *Câu hỏi:* Hệ thống đồng bộ có đáp ứng cam kết SLA 99.9% không? Có tắc nghẽn ở hệ thống nguồn nào?
* **Kỹ sư vận hành (Ops / Site Reliability Engineers):**
  - *Câu hỏi:* Lượt chạy nào đang bị lỗi? Bước nào (Fetch, Map, Insert) tốn nhiều thời gian nhất?
* **Phân tích viên Dữ liệu (Data Analysts):**
  - *Câu hỏi:* Có bao nhiêu trường bị lệch giữa EOS và DataHub? Phân bố ngoại lai (outliers) như thế nào?

### 2.2. Tiêu chí nghiệm thu (Acceptance Criteria)
1. **AC-01 (Đầy đủ KPI):** Hiển thị rõ ràng 5 KPI chính trên trang tổng quan (Overview).
2. **AC-02 (Lọc đa chiều):** Hỗ trợ lọc theo Nguồn (Source System: ETS/EOS), Đối tượng (Object: USER, TASK, PROJECT...), Trạng thái (SUCCESS, FAILED) và Thời gian.
3. **AC-03 (Khả năng Drill-through):** Cho phép người dùng bấm vào một lượt chạy bất kỳ để xem chi tiết tiến trình waterfall của các bước (`middleware_sync_steps`).
4. **AC-04 (Bảo mật PII):** Tuyệt đối không hiển thị mật khẩu, token hoặc thông tin nhạy cảm thô trên báo cáo.
5. **AC-05 (Đối soát số liệu):** Báo cáo đối soát (Reconciliation) phải chỉ rõ số lượng và tỷ lệ sai lệch theo từng trường dữ liệu.
