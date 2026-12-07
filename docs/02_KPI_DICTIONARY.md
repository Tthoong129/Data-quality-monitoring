# TỪ ĐIỂN CHỈ SỐ KPI VẬN HÀNH ĐỒNG BỘ (KPI DICTIONARY)
**Dự án:** Hệ thống Giám sát Vận hành Đồng bộ Dữ liệu và Cảnh báo (Middleware Control Tower)  
**Mã Task:** DA-BTT-03  
**Sinh viên thực hiện:** Bùi Tấn Thông (MSSV: 2001210999) - Lớp 14DHTH09

---

## BẢNG ĐỊNH NGHĨA 5 CHỈ SỐ KPI CỐT LÕI

| STT | Tên Chỉ Số (KPI) | Mã Ký Hiệu | Đơn Vị | Mức Hạt Dữ Liệu (Grain) | Công Thức Tính Toán | Xử Lý Khi Mẫu = 0 / NULL | Ý Nghĩa Nghiệp Vụ & Ngưỡng SLA |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **1** | **Tỷ lệ đồng bộ thành công** *(Success Rate)* | `KPI_SR` | Phấn trăm (%) | 1 Lượt chạy (Run level) | `(Số lượt status='SUCCESS' / Tổng số lượt chạy) * 100` | Trả về 100.0% nếu tổng số lượt chạy = 0. Sử dụng `DIVIDE()` trong DAX. | Đo lường độ tin cậy của middleware. Cam kết SLA >= 99.5%. Thực tế đạt **99.91%**. |
| **2** | **Tỷ lệ đồng bộ thất bại** *(Failure Rate)* | `KPI_FR` | Phần trăm (%) | 1 Lượt chạy (Run level) | `(Số lượt status='FAILED' hoặc has_error=TRUE / Tổng số lượt chạy) * 100` | Trả về 0.0% nếu không có lượt chạy nào. | Chỉ báo kích hoạt cảnh báo sự cố P1. Ngưỡng cảnh báo: > 0.5%. Thực tế là **0.09%**. |
| **3** | **Thông lượng xử lý** *(Throughput)* | `KPI_TP` | Bản ghi / giây *(rec/sec)* | Toàn hệ thống / theo ngày | `Tổng số bản ghi xử lý / Tổng số giây thực thi (duration_seconds)` | Nếu tổng giây = 0 hoặc NULL, trả về 0. Tránh lỗi chia cho 0. | Đánh giá năng lực tải của đường ống tích hợp. Đạt trung bình **2.17 rec/s**. |
| **4** | **Thời gian thực thi** *(Duration)* | `KPI_DUR` | Giây *(seconds)* hoặc mili-giây *(ms)* | 1 Lượt chạy / 1 Bước chạy | `ended_at - started_at` (tính bằng giây) | Nếu ended_at bị khuyết thiếu, ghi nhận trạng thái TIMEOUT / WARNING. | Đo lường tốc độ phản hồi. Ngưỡng cảnh báo chậm: > 1.5 giây. Thực tế trung bình **0.46 giây**. |
| **5** | **Độ trễ dữ liệu / Xếp hàng** *(Freshness / Queue Latency)* | `KPI_LAT` | Giây *(seconds)* | 1 Bản ghi phát sinh | `epoch(started_at) - epoch(created_at)` | Nếu thời điểm tạo bị rỗng, lấy timestamp nạp làm mặc định. | Đo lường độ trễ từ lúc nguồn tạo bản ghi đến khi middleware bắt đầu xử lý. |

---

## CHI TIẾT TRƯỜNG HỢP GÓC & XỬ LÝ DỮ LIỆU BẤT THƯỜNG (CORNER CASES)

1. **Lượt chạy không kết thúc (Dangling / Incomplete Runs):**
   - *Biểu hiện:* Có `started_at` nhưng `ended_at` là NULL.
   - *Xử lý:* Đánh dấu trạng thái `STALLED`, ghi nhận `duration = Current_Timestamp - started_at`. Nếu vượt quá 30 giây thì cưỡng chế chuyển sang `FAILED` và gửi cảnh báo P1.
2. **Lỗi bước nội bộ nhưng Run mang cờ SUCCESS:**
   - *Biểu hiện:* Bảng `middleware_sync_steps` có bước mang trạng thái FAILED nhưng `middleware_sync_runs` chưa cập nhật.
   - *Xử lý:* Sử dụng biểu thức logic: `has_error = TRUE OR status = 'FAILED'` để bắt trọn vẹn toàn bộ các lỗi tiềm ẩn.
3. **Phân biệt Lệch Dữ Liệu (Data Drift) vs Lỗi Đồng Bộ (Sync Error):**
   - *Lỗi Đồng Bộ:* Quá trình truyền tải thất bại, bản ghi không được tạo tại DataHub (HTTP 500, Timeout).
   - *Lệch Dữ Liệu (Field Drift):* Quá trình đồng bộ hoàn tất (HTTP 200) nhưng giá trị trường không khớp (như lệch format số điện thoại). Được theo dõi riêng qua bảng đối soát `middleware_reconciliation_details`.
