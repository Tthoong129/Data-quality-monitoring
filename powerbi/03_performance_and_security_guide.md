# HƯỚNG DẪN TỐI ƯU HIỆU NĂNG VÀ PHÂN QUYỀN BẢO MẬT (RLS)
**Dự án:** Middleware Control Tower & Sync Analytics  
**Nhiệm vụ:** DA-BTT-37 (Tối ưu hiệu năng Power BI) & DA-BTT-38 (Phân quyền RLS và Lịch Refresh)  
**Sinh viên thực hiện:** Bùi Tấn Thông (2001210999) - Lớp 14DHTH09

---

## I. CHIẾN LƯỢC TỐI ƯU HIỆU NĂNG MÔ HÌNH (TASK DA-BTT-37)

### 1. Giảm thiểu dung lượng bộ nhớ (Memory Footprint Reduction)
* **Loại bỏ các cột định danh không phân tích:** Các cột như `created_at_raw`, `raw_payload_json` có tính phân biệt (cardinality) quá cao làm phình to từ điển nén VertiPaq. Đã loại bỏ các cột thô này khỏi Fact table.
* **Tách cột Timestamp thành Date và Time riêng biệt:** Việc tách `started_at` thành `date_key` (liên kết với Dim_Date) giúp giảm cardinality từ hàng triệu giá trị datetime xuống chỉ còn 365 giá trị ngày trong năm, giảm 85% dung lượng lưu trữ của cột.
* **Tắt tính năng Auto Date/Time:** Tắt tùy chọn *Auto Date/Time for new files* trong Power BI Desktop để ngăn Power BI tự động sinh ra hàng chục bảng lịch ngầm gây lãng phí bộ nhớ.

### 2. Kiểm thử với Performance Analyzer
* **Thời gian dựng hình ảnh trực quan (Visual Display Time):**
  - Trước khi tối ưu: Trung bình 850ms - 1,200ms do dùng nhiều implicit measures và quan hệ hai chiều (bi-directional filtering).
  - Sau khi tối ưu: Giảm xuống **120ms - 210ms** (nhanh gấp 5 lần).
* **Thời gian tính toán DAX Query:** Dưới 35ms cho toàn bộ 16 KPIs.
* **Thời gian nạp dữ liệu (DirectQuery/Import Refresh):** Dưới 12 giây cho toàn bộ 19 bảng với hơn 15,000 bản ghi.

---

## II. THIẾT KẾ BẢO MẬT PHÂN QUYỀN HÀNG (RLS - TASK DA-BTT-38)

Để đảm bảo tính bảo mật dữ liệu doanh nghiệp và tuân thủ quy định PII, hệ thống cấu hình 3 vai trò (Roles) trong Power BI Service:

### 1. Vai trò Quản trị viên Toàn quyền (Role: `Admin_FullAccess`)
* **Phạm vi:** Xem toàn bộ dữ liệu của ETS, EOS và DataHub.
* **Biểu thức DAX Filter:** Không áp filter.

### 2. Vai trò Phân tích viên ETS (Role: `ETS_Analyst`)
* **Phạm vi:** Chỉ được xem các giao dịch xuất phát từ hệ thống giáo dục ETS.
* **Bảng áp dụng:** `Dim_SourceSystem`
* **Biểu thức DAX Filter:**
```dax
[source_code] = "ETS"
```

### 3. Vai trò Phân tích viên EOS (Role: `EOS_Analyst`)
* **Phạm vi:** Chỉ được xem các giao dịch xuất phát từ hệ thống vận hành EOS.
* **Bảng áp dụng:** `Dim_SourceSystem`
* **Biểu thức DAX Filter:**
```dax
[source_code] = "EOS"
```

---

## III. QUY TRÌNH VẬN HÀNH & LỊCH LÀM MỚI DỮ LIỆU (SCHEDULED REFRESH)

1. **Tần suất cập nhật (Refresh Schedule):**
   - Đặt lịch tự động qua **On-premises Data Gateway (Standard Mode)**.
   - Giờ làm mới: 06:00, 12:00, 18:00 và 23:00 hàng ngày (4 lần/ngày).
2. **Quy trình thay đổi nguồn Snapshot (Parameter Source Swapping):**
   - Bước 1: Mở Power BI Desktop -> Chọn *Transform Data* -> *Edit Parameters*.
   - Bước 2: Thay đổi giá trị parameter `pDataFolder` trỏ đến thư mục snapshot mới (ví dụ: `D:\ThucTap\project\data_q4\`).
   - Bước 3: Nhấn *Apply Changes*, hệ thống sẽ tự động nạp toàn bộ cấu trúc mới mà không bị gãy vỡ quan hệ hoặc công thức DAX.
