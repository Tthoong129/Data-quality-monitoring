# HƯỚNG DẪN THIẾT KẾ DASHBOARD POWER BI 2 TRANG CHUẨN ENTERPRISE
## BỘ CỤC DÀY ĐẶC & CHUYÊN NGHIỆP ĐỂ CHỤP ẢNH BÁO CÁO THỰC TẬP VÀ THUYẾT TRÌNH BẢO VỆ

---

## 1. THÔNG SỐ CANVAS VÀ TÀI NGUYÊN NGUỒN
- **Độ phân giải trang chuẩn:** 16:9 (`1280 x 720 px`) hoặc Canvas tùy biến (`1600 x 900 px`) để bố trí nhiều biểu đồ mà không bị chật.
- **File dữ liệu nguồn:** `D:\ThucTap\project\bi_analytics\EdTech_PowerBI_Dataset.xlsx` (Đã có sẵn 6 sheet sạch gồm Star Schema và View tổng hợp).
- **Giao diện web trực quan để tham khảo và chụp ảnh ngay:**
  - Chạy lệnh: `streamlit run run_dashboard.py` (Đang chạy tại: `http://localhost:8501`).
  - Giao diện có sẵn 2 trang với màu sắc Slate Navy/Blue chuẩn SaaS.

---

## 2. TRANG 1: EXECUTIVE LEARNING ANALYTICS DASHBOARD (TỔNG QUAN LÃNH ĐẠO)

### 2.1. Sơ đồ bố cục trang 1 (14 Visual Elements)
```
+-------------------------------------------------------------------------------------------------------------------+
| [BANNER TIÊU ĐỀ]: EXECUTIVE LEARNING ANALYTICS DASHBOARD - SMART EDTECH PLATFORM               (ETECHS & HUIT)    |
+-------------------------------------------------------------------------------------------------------------------+
| [CARD 1]         [CARD 2]         [CARD 3]         [CARD 4]         [CARD 5]         [CARD 6]                     |
| Tổng Học viên    Hoàn thành MT    Điểm TB Bài tập  SV Cần Hỗ trợ    Điểm Gắn kết CĐ  Tổng Giờ Tích lũy            |
| 200 SV           68.5%            83.4 / 100       14 SV (At-Risk)  12,450 pts       18,420 hrs                   |
+-------------------------------------------------------------------------------------------------------------------+
| [SLICER 1]: Chọn Pod [v]          | [SLICER 2]: Chọn Trình độ [v]   | [SLICER 3]: Chọn Chuyên ngành [v]           |
+-----------------------------------+---------------------------------+---------------------------------------------+
| [VISUAL 1: Bar Chart Ngang]       | [VISUAL 2: Donut Chart]         | [VISUAL 3: Scatter Plot]                    |
| Top Pod có Điểm TB Cao nhất       | Cơ cấu Trình độ Học viên        | Tương quan Giờ học & Điểm số                |
| - Y-axis: PodName                 | - Legend: CurrentLevel          | - X-axis: TotalStudyHours                   |
| - X-axis: AvgSubmissionScore      | - Values: Count of StudentKey   | - Y-axis: AvgSubmissionScore                |
| - Color: Gradient xanh dương      | - Hole: 60%                     | - Legend: CurrentLevel                      |
+-----------------------------------+---------------------------------+---------------------------------------------+
| [VISUAL 4: Treemap]               | [VISUAL 5: Radial Gauge]        | [VISUAL 6: Histogram]                       |
| Bản đồ Tương tác Thảo luận Pod    | Thước đo Tiến độ vs KPI (80%)   | Phân bổ Phổ điểm Bài tập Toàn trường        |
| - Category: PodName               | - Value: GoalCompletionRatePct  | - Values: Score                             |
| - Values: EngagementScore         | - Target: 80% (Benchmark)       | - Bins: 10                                  |
+-----------------------------------+---------------------------------+---------------------------------------------+
| [BẢNG 1: Matrix Table with Data Bars]                                                                             |
| Bảng Tổng hợp Chỉ số Năng lực & Rủi ro theo Chuyên ngành Đào tạo                                                  |
| - Cột: Chuyên ngành, Số lượng SV, Điểm TB Bài tập, Tiến độ Hoàn thành % (Data Bars), Giờ học TB, SV Cần Hỗ trợ    |
+-------------------------------------------------------------------------------------------------------------------+
```

### 2.2. Hướng dẫn thiết lập từng Visual trang 1
1. **6 Thẻ KPI Cards:** Thả trường từ `View_StudentProgressSummary`.
2. **3 Bộ lọc Slicers:** Dropdown `Dim_Pod[PodName]`, `Dim_Student[CurrentLevel]`, `Dim_Student[TargetField]`.
3. **Clustered Bar Chart:** Y: `PodName`, X: `AvgSubmissionScore`.
4. **Donut Chart:** Legend: `CurrentLevel`, Values: `StudentKey` (Count).
5. **Scatter Chart:** X: `TotalStudyHours`, Y: `AvgSubmissionScore`, Legend: `CurrentLevel`.
6. **Treemap:** Category: `PodName`, Values: `EngagementScore`.
7. **Gauge:** Value: `GoalCompletionRatePct`, Target: 80.
8. **Table / Matrix:** Bật Format -> Cell elements -> **Data bars** cho cột tiến độ hoàn thành.

---

## 3. TRANG 2: STUDENT PERFORMANCE & AUDIT TRAIL (CHI TIẾT HỌC VIÊN & KIỂM TOÁN)

### 3.1. Sơ đồ bố cục trang 2 (6 Module Phân tích Chuyên sâu)
```
+-------------------------------------------------------------------------------------------------------------------+
| [BANNER TIÊU ĐỀ]: STUDENT PERFORMANCE & AUDIT TRAIL DASHBOARD                                  (ETECHS & HUIT)    |
+-------------------------------------------------------------------------------------------------------------------+
| [SLICER]: Chọn Học viên (Họ tên)  | [CARD THÔNG TIN CÁ NHÂN]: Bùi Tấn Thông | MSSV: 2001210999 | Pod 01 | Advanced |
+-------------------------------------------------------------------------------------------------------------------+
| [CARD 1]         [CARD 2]         [CARD 3]         [CARD 4]         [CARD 5]                                      |
| Hạng trong Pod   Hạng Toàn trường Tiến độ Cá nhân  Điểm TB Bài tập  Tổng Giờ Tích lũy                             |
| #1 Top Pod       #3 Toàn trường   88.5%            86.8 / 100       185.5 hrs                                     |
+----------------------------------------------------+--------------------------------------------------------------+
| [BẢNG 2: Goal Checklist Table with Progress Bars]  | [VISUAL 7: Personal Radial Gauge with Delta]                 |
| Danh sách Mục tiêu Học tập Cá nhân                 | Thước đo Tiến độ Cá nhân vs Target (100%)                    |
| - Cột: Mã Môn, Tên Mục tiêu, Tiến độ % (Data Bars) | - Value: GoalCompletionRatePct                               |
|   Điểm Mục tiêu, Trạng thái (Active / Completed)   | - Target: 100% | Delta: +18.5% vs Benchmark                  |
+----------------------------------------------------+--------------------------------------------------------------+
| [VISUAL 8: Clustered Column Chart]                 | [VISUAL 9: Donut Chart Trạng thái Mục tiêu]                  |
| Lịch sử Điểm số Từng Bài Nộp vs Chuẩn Đạt (65đ)    | Cơ cấu Tỷ lệ Trạng thái Mục tiêu                             |
| - X-axis: Lần nộp bài                              | - Legend: GoalStatus (Active / Completed / Cancelled)        |
| - Y-axis: Score | Constant line: 65                | - Values: Count of GoalKey                                   |
+----------------------------------------------------+--------------------------------------------------------------+
| [BẢNG 3: Audit Trail Log Table - Chiết xuất từ trường JSONB PostgreSQL]                                           |
| Nhật ký Kiểm toán Row-Level Security không thể sửa đổi:                                                           |
| - Cột: Thời điểm, Mã Bản ghi, Học viên, Hành động (INSERT/UPDATE/DELETE), Giá trị cũ, Giá trị mới (JSONB), Actor  |
+-------------------------------------------------------------------------------------------------------------------+
```

### 3.2. Hướng dẫn thiết lập từng Visual trang 2
1. **Dropdown chọn học viên:** `Dim_Student[FullName]` (Để mặc định là `Bùi Tấn Thông`).
2. **5 Thẻ cá nhân:** Thả các trường `RankInPod`, `OverallRank`, `GoalCompletionRatePct`, `AvgSubmissionScore`, `TotalStudyHours`.
3. **Bảng mục tiêu cá nhân:** Thả từ `Fact_GoalProgress` với các cột `SubjectCode`, `GoalTitle`, `ProgressPercent`, `TargetScore`, `GoalStatus`. Bật Data bars cho cột `ProgressPercent`.
4. **Gauge cá nhân:** Đo lường tiến độ cá nhân với vạch đỏ/vàng/xanh.
5. **Biểu đồ cột điểm bài tập:** Lấy từ `Fact_Submissions` của học viên, thêm đường tham chiếu `Constant line = 65` (Chuẩn đạt).
6. **Bảng Audit Log:** Thể hiện minh chứng kỹ thuật nâng cao: Audit trail chiết xuất từ trigger PostgreSQL lưu vết lịch sử `old_data` và `new_data`.

---

## 4. CHIẾN THUẬT CHỤP ẢNH & ĐƯA VÀO BÁO CÁO THỰC TẬP

1. **Cách 1: Chụp trực tiếp từ Web Streamlit (Nhanh nhất & Đẹp nhất)**
   - Mở trình duyệt tại `http://localhost:8501`.
   - Trang 1: Chọn menu "Trang 1: Executive Overview", phóng to toàn màn hình (`F11`), nhấn `Win + Shift + S` chụp toàn bộ giao diện -> Dán vào **Hình 4.1: Báo cáo Giám sát Hiệu suất Đào tạo Hệ thống (Executive Overview)** trong file Word.
   - Trang 2: Chọn menu "Trang 2: Student Performance & Audit Trail", nhấn `Win + Shift + S` chụp toàn bộ giao diện -> Dán vào **Hình 4.2: Báo cáo Theo dõi Chi tiết Tiến độ Học viên & Nhật ký Kiểm toán JSONB** trong file Word.

2. **Cách 2: Kéo thả trên Power BI Desktop**
   - Mở `D:\powerbi\bin\PBIDesktop.exe`.
   - Get Data -> Chọn file Excel: `D:\ThucTap\project\bi_analytics\EdTech_PowerBI_Dataset.xlsx`.
   - Chọn tất cả 6 sheet và bấm Load.
   - Tạo Tab 1 ("Executive Overview") và Tab 2 ("Student Performance") làm theo bảng checklist ở mục 2 và mục 3 trên.
