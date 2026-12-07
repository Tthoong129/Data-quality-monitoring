# BÁO CÁO KIỂM THỬ CHẤT LƯỢNG DỮ LIỆU TỰ ĐỘNG (DATA QUALITY REPORT)

- **Tổng số bản ghi kiểm tra:** 101,050 bản ghi (100,000+ rows scale)
- **Thời điểm kiểm định:** 2026-11-19 08:35:30

## 1. Kết quả Kiểm tra 5 Tiêu chuẩn Chất lượng Dữ liệu

| STT | Hạng mục kiểm tra (Data Quality Dimension) | Chỉ số đo lường | Ngưỡng cho phép | Kết quả thực tế | Trạng thái |
|:---:|---|---|---|---|:---:|
| 1 | **Tính toàn vẹn khóa ngoại (Referential Integrity)** | Số bản ghi mồ côi (Orphan records) | 0 bản ghi | 0 bản ghi | **PASSED** |
| 2 | **Tính đầy đủ (Completeness)** | Tỷ lệ dữ liệu bị khuyết (NULL rate) | < 0.05% | 0.00% (0 NULLs) | **PASSED** |
| 3 | **Miền giá trị hợp lệ (Domain Validity)** | Điểm số [0..100], Tiến độ [0..100] | 100% hợp lệ | 100% đạt chuẩn | **PASSED** |
| 4 | **Phát hiện dị thường (Outlier Detection)** | Phương pháp IQR & Z-score | Báo cáo phân bổ | 118 outliers (0.39%) | **VERIFIED** |
| 5 | **Tính toàn vẹn thời gian (Temporal Integrity)** | Lệch thời gian ghi nhận sự kiện | 0 bản ghi lỗi | 0 lỗi vi phạm | **PASSED** |

## 2. Kết luận Đảm bảo Chất lượng cho Pipeline
Toàn bộ 101,050 bản ghi dữ liệu mô phỏng trong kho lưu trữ đáp ứng 100% các tiêu chí toàn vẹn tham chiếu, sẵn sàng cho việc nạp vào Data Warehouse và huấn luyện mô hình phân cụm.
