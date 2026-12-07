# HƯỚNG DẪN TỪNG BƯỚC XÂY DỰNG DASHBOARD POWER BI TỪ A ĐẾN Z
**Đề tài:** Hệ thống Giám sát Vận hành Đồng bộ Dữ liệu và Cảnh báo (Middleware Control Tower)  
**Phân hệ:** Vận hành đồng bộ và cảnh báo  
**Sinh viên thực hiện:** Bùi Tấn Thông (2001210999) - Lớp 14DHTH09  

---

## TỔNG QUAN TÀI NGUYÊN ĐÃ CHUẨN BỊ SẴN SÀNG
Toàn bộ dữ liệu và công thức đã được chuẩn bị sẵn, bạn chỉ cần mở Power BI Desktop và làm theo các bước dưới đây:
1. **File dữ liệu Master:** `d:\ThucTap\project\data\PowerBI_Control_Tower_Dataset.xlsx` (đã có sẵn 7 bảng sạch sẽ).
2. **File DAX Copy-Paste nhanh:** `d:\ThucTap\project\powerbi\DAX_MEASURES_COPY_PASTE.txt`.
3. **File Giao diện màu chuẩn (Theme JSON):** `d:\ThucTap\project\powerbi\Control_Tower_Theme.json`.

---

## BƯỚC 1: IMPORT DỮ LIỆU VÀO POWER BI DESKTOP (TASK DA-BTT-08)
1. Mở phần mềm **Power BI Desktop**.
2. Trên thanh Ribbon, chọn **Home -> Get Data -> Excel workbook**.
3. Chọn file: `D:\ThucTap\project\data\PowerBI_Control_Tower_Dataset.xlsx`.
4. Trong cửa sổ **Navigator**, tích chọn đủ cả 7 sheets:
   * ☑ `Fact_SyncRuns`
   * ☑ `Dim_Date`
   * ☑ `Dim_SourceSystem`
   * ☑ `Dim_Object`
   * ☑ `Fact_Reconciliation`
   * ☑ `Dim_QualityRules`
   * ☑ `Sync_Steps`
5. Nhấn nút **Load** (Chỉ mất 3 - 5 giây để nạp xong).

---

## BƯỚC 2: THIẾT LẬP MỐI QUAN HỆ TRONG MODEL VIEW (TASK DA-BTT-28, 29, 30)
1. Bấm vào biểu tượng **Model View** ở thanh bên trái (hình 3 khối hộp kết nối).
2. Kéo thả chuột để nối 4 mối quan hệ chuẩn Star Schema (1-to-Many `1:*`, Single Filter Direction):
   * Nối `Dim_Date[date_key]` $\rightarrow$ `Fact_SyncRuns[date_key]`
   * Nối `Dim_SourceSystem[source_key]` $\rightarrow$ `Fact_SyncRuns[source_key]`
   * Nối `Dim_Object[object_key]` $\rightarrow$ `Fact_SyncRuns[object_key]`
   * Nối `Dim_Object[object_key]` $\rightarrow$ `Fact_Reconciliation[object_key]`
3. Đánh dấu bảng ngày chuẩn: Chuột phải vào bảng `Dim_Date` $\rightarrow$ Chọn **Mark as date table** $\rightarrow$ Chọn cột `full_date` $\rightarrow$ Nhấn **OK**.

---

## BƯỚC 3: TẠO BẢNG MEASURES & NHẬP 16 CÔNG THỨC DAX (TASK DA-BTT-31, 32, 33)
1. Trên tab **Home**, nhấn nút **Enter Data**.
2. Đổi tên bảng thành `_Measures` $\rightarrow$ Nhấn **Load**.
3. Mở file [DAX_MEASURES_COPY_PASTE.txt](file:///d:/ThucTap/project/powerbi/DAX_MEASURES_COPY_PASTE.txt).
4. Chuột phải vào `_Measures` $\rightarrow$ Chọn **New measure** $\rightarrow$ Copy từng công thức dán vào thanh công thức fx (Nhấn Enter):
   * **8 Measure cơ bản:** `Total Sync Runs`, `Success Runs`, `Failed Runs`, `Success Rate Pct`, `Failure Rate Pct`, `Distinct Correlations`, `Avg Duration Sec`, `Throughput Rec Per Sec`.
   * **4 Measure thời gian:** `MTD Sync Runs`, `PM Sync Runs`, `MoM Growth Pct`, `Rolling 7D Avg Duration`.
   * **4 Measure nâng cao:** `Rank Object By Duration`, `Duration Variance vs SLA`, `Pct Variance vs SLA`, `Total Discrepancies`.

---

## BƯỚC 4: NHẬP THEME MÀU SẮC CHUYÊN NGHIỆP
1. Trên thanh Ribbon, chọn tab **View** $\rightarrow$ Bấm mũi tên xổ xuống tại mục **Themes**.
2. Chọn **Browse for themes** $\rightarrow$ Chọn file: `D:\ThucTap\project\powerbi\Control_Tower_Theme.json`.
3. Toàn bộ font chữ và màu sắc biểu đồ sẽ tự động chuyển sang phong cách doanh nghiệp hiện đại.

---

## BƯỚC 5: THIẾT KẾ CÁC TRANG BÁO CÁO (DASHBOARD PAGES)

### TRANG 1: TỔNG QUAN VẬN HÀNH (OVERVIEW - TASK DA-BTT-34)
* **Tiêu đề trang:** BẢNG ĐIỀU KHIỂN VẬN HÀNH ĐỒNG BỘ DỮ LIỆU & CẢNH BÁO (CONTROL TOWER).
* **Hàng 5 thẻ KPI Card trên cùng:**
  1. Card 1: Kéo measure `[Total Sync Runs]` (Hiển thị: 1,131).
  2. Card 2: Kéo measure `[Success Rate Pct]` (Format số: 99.91%).
  3. Card 3: Kéo measure `[Failure Rate Pct]` (Format số: 0.09%).
  4. Card 4: Kéo measure `[Avg Duration Sec]` (Format số: 0.46s).
  5. Card 5: Kéo measure `[Throughput Rec Per Sec]` (Format số: 2.17 rec/s).
* **2 Bộ lọc Slicer góc trái:**
  - Slicer 1: Kéo `Dim_SourceSystem[source_code]` (chọn ETS / EOS).
  - Slicer 2: Kéo `Dim_Object[object_code]` (chọn USER, TASK, PROJECT...).
* **Biểu đồ Clustered Bar Chart:**
  - Y-axis: `Dim_Object[object_name]`
  - X-axis: `[Avg Duration Sec]`
  - Tiêu đề: "Thời gian xử lý trung bình theo Đối tượng".
* **Biểu đồ Donut Chart:**
  - Legend: `Dim_SourceSystem[source_name]`
  - Values: `[Total Sync Runs]`
  - Tiêu đề: "Tỷ trọng lượt đồng bộ theo Nguồn".
* **Biểu đồ Line Chart:**
  - X-axis: `Dim_Date[full_date]`
  - Y-axis: `[Total Sync Runs]`
  - Tiêu đề: "Xu hướng lượt đồng bộ theo ngày".

### TRANG 2: KHOAN SÂU CHI TIẾT & SỰ CỐ (DRILL-THROUGH - TASK DA-BTT-35)
* **Cấu hình Drill-Through:** Trong khung Visualizations của Trang 2, tại mục **Drill-through fields**, kéo cột `Fact_SyncRuns[run_key]` vào.
* **Bảng chi tiết (Table visual):** Kéo các cột `Fact_SyncRuns[run_key]`, `correlation_key`, `status`, `duration_seconds`, `queue_latency_sec`.
* **Biểu đồ Waterfall / Stacked Bar:** Kéo `Sync_Steps[name]` vào Axis và `Sync_Steps[duration_ms]` vào Values để xem tiến trình thực thi từng bước của Run được chọn.
* **Nút bấm Quay lại (Back Button):** Chọn Insert $\rightarrow$ Buttons $\rightarrow$ Back để người dùng quay lại trang 1 sau khi drill-through.

### TRANG 3: CHẤT LƯỢNG DỮ LIỆU & ĐỐI SOÁT (TASK DA-BTT-24 & 25)
* **Bảng 12 Quy tắc chất lượng:** Kéo bảng `Dim_QualityRules` vào Table visual (Mã Rule, Tên Quy Tắc, Mức Độ, Tỷ Lệ Đạt).
* **Biểu đồ Donut Loại Sai Lệch Đối Soát:**
  - Legend: `Fact_Reconciliation[mismatch_type]`
  - Values: `[Total Discrepancies]`
  - Kết quả: FIELD_DIFF chiếm 98.7% (152 ca), STATUS_DIFF chiếm 1.3% (2 ca).

---

## BƯỚC 6: LƯU FILE VÀ CHỤP ẢNH MINH CHỨNG VÀO BÁO CÁO (TASK DA-BTT-40)
1. Nhấn **File -> Save As**, lưu file với tên:
   `D:\ThucTap\project\powerbi\Control_Tower_Dashboard_BuiTanThong.pbix`
2. Chụp lại ảnh Model View và ảnh 3 trang Dashboard để sẵn sàng trình chiếu trong buổi bảo vệ thực tập tốt nghiệp!
