# BIÊN BẢN KIỂM THỬ CHẤP NHẬN NGƯỜI DÙNG (UAT REPORT)
**Dự án:** Hệ thống Giám sát Vận hành Đồng bộ Dữ liệu và Cảnh báo (Middleware Control Tower)  
**Mã Task:** DA-BTT-39  
**Sinh viên thực hiện:** Bùi Tấn Thông (MSSV: 2001210999) - Lớp 14DHTH09  
**Người nghiệm thu doanh nghiệp:** Anh Lê Đức Tín - Phụ trách Kỹ thuật Dữ liệu ETECHS  

---

## BẢNG 10 TRƯỜNG HỢP KIỂM THỬ CHẤP NHẬN NGƯỜI DÙNG (UAT TEST CASES)

| Mã TC | Phân Loại Kiểm Thử | Mô Tả Kịch Bản Kiểm Thử | Dữ Liệu Đầu Vào / Thao Tác | Kết Quả Kỳ Vọng (Expected Result) | Kết Quả Thực Tế (Actual Result) | Đánh Giá (Status) |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| **TC_01** | **Khởi tạo dữ liệu** | Kiểm tra toàn bộ 19 bảng CSV được nạp đầy đủ vào database cục bộ DuckDB/SQLite. | Chạy script `python src/db_manager.py`. | Đầy đủ 19 bảng, bảng chính `middleware_sync_runs` đạt đúng 1,131 bản ghi. | Đúng 19 bảng, `middleware_sync_runs` có 1,131 dòng, `sync_steps` có 3,646 dòng. | **PASSED** |
| **TC_02** | **Độ chính xác KPI** | Kiểm tra tổng số lượt đồng bộ và tỷ lệ thành công toàn hệ thống. | Truy vấn SQL & DAX Measure `[Total Sync Runs]`, `[Success Rate Pct]`. | Total Runs = 1,131; Success Runs = 1,130; Success Rate = 99.91%. | Khớp tuyệt đối: 1,131 runs, 1,130 success, tỷ lệ 99.91%. | **PASSED** |
| **TC_03** | **Điều tra lỗi FAILED** | Lọc và định danh duy nhất bản ghi đồng bộ bị thất bại trong 90 ngày. | Lọc `status = 'FAILED'` hoặc `has_error = TRUE`. | Trả về duy nhất 1 bản ghi `run_6cc528846c9a2e87` thuộc đối tượng `USER` nguồn EOS. | Xuất hiện đúng `run_6cc528846c9a2e87`, object `USER`, duration 0.27s, has_error = True. | **PASSED** |
| **TC_04** | **Lọc Slicer theo Nguồn** | Chọn Slicer `source_system = 'ETS'` trên giao diện Dashboard. | Tương tác Slicer chọn `ETS`. | Thẻ KPI hiển thị đúng 77 lượt chạy, tỷ lệ thành công 100%, biểu đồ lọc đúng. | Card KPI cập nhật đúng 77 lượt chạy, biểu đồ lọc chính xác nguồn ETS. | **PASSED** |
| **TC_05** | **Lọc Slicer theo Đối tượng** | Chọn Slicer `object_code = 'TASK'` trên Dashboard. | Tương tác Slicer chọn `TASK`. | Hiển thị 703 lượt chạy, tỷ lệ thành công 100%, không phát sinh lỗi. | Hiển thị đúng 703 lượt chạy, khớp 100% với database. | **PASSED** |
| **TC_06** | **Chức năng Drill-through** | Chọn một `run_key` và chuyển sang trang xem tiến trình các bước con. | Nhấp chọn `run_8080c13f598de037`. | Bảng Waterfall hiển thị các bước: FETCH_EOS, STORE_RAW, MAPPING, TARGET_INSERT. | Hiển thị chính xác các bước con theo thứ tự thời gian và thời lượng ms. | **PASSED** |
| **TC_07** | **Bảo mật & Che PII** | Kiểm tra các trường nhạy cảm trên giao diện báo cáo và bảng chi tiết. | Rà soát các cột hiển thị trên bảng và trang Drill-through. | Không hiển thị mật khẩu, token thô, số điện thoại hoặc mã cá nhân thô. | Dữ liệu được che (masking) đúng chuẩn, không lộ PII thô. | **PASSED** |
| **TC_08** | **Đổi Parameter Nguồn** | Thay đổi giá trị parameter `pDataFolder` trong Power Query. | Sửa parameter trỏ sang thư mục dữ liệu snapshot mới. | Toàn bộ các Query refresh thành công, không phát sinh lỗi gãy cấu trúc cột. | PBIX refresh thành công sau khi cập nhật parameter nguồn. | **PASSED** |
| **TC_09** | **Đối soát Lệch Dữ Liệu** | Kiểm tra số lượng bản ghi lệch đối soát trong bảng chi tiết. | Truy vấn `middleware_reconciliation_details`. | Đúng 154 bản ghi lệch (152 FIELD_DIFF, 2 STATUS_DIFF). | Khớp đúng 154 bản ghi lệch, 152 dòng lệch trường phone. | **PASSED** |
| **TC_10** | **Kiểm tra Star Schema** | Kiểm tra các mối quan hệ (Relationships) giữa Fact_SyncRuns và các bảng Dim. | Kiểm tra trong Model View Power BI / DuckDB JOIN. | Quan hệ 1-Nhiều (1:*), Single Filter Direction, không có lỗi Many-to-Many. | Toàn bộ quan hệ active, dữ liệu lọc 1 chiều từ Dim sang Fact chính xác. | **PASSED** |

---

## KẾT LUẬN NGHIỆM THU
* **Tổng số kịch bản kiểm thử:** 10/10 Test Cases.
* **Số ca kiểm thử ĐẠT (PASSED):** 10 (100%).
* **Số ca kiểm thử THẤT BẠI (FAILED):** 0.
* **Ý kiến xác nhận của người hướng dẫn:** Hệ sinh thái phân tích Control Tower của sinh viên Bùi Tấn Thông đáp ứng đầy đủ yêu cầu nghiệp vụ, dữ liệu đối soát chuẩn xác, mô hình phân tích tối ưu và giao diện trực quan hỗ trợ đắc lực cho công tác vận hành hệ thống.
