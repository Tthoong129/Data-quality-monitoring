# BỘ CÔNG THƯƠNG
# TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH
## KHOA CÔNG NGHỆ THÔNG TIN

---

# BÁO CÁO THỰC TẬP NGHỀ NGHIỆP

### ĐỀ TÀI:
## HỆ THỐNG GIÁM SÁT VẬN HÀNH ĐỒNG BỘ DỮ LIỆU VÀ CẢNH BÁO
### (MIDDLEWARE CONTROL TOWER & DATA SYNC ANALYTICS PLATFORM)

- **Giảng viên hướng dẫn:** ThS. Phan Thị Ngọc Mai
- **Người hướng dẫn doanh nghiệp:** Lê Đức Tín (Phụ trách Kỹ thuật Dữ liệu & AI)
- **Sinh viên thực hiện:** BÙI TẤN THÔNG
- **Mã số sinh viên:** 2001210999
- **Lớp:** 14DHTH09
- **Ngành:** Công nghệ Thông tin
- **Khóa học:** 2021 – 2025
- **Vị trí thực tập:** Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)
- **Phân hệ đảm nhiệm:** Vận hành đồng bộ và cảnh báo (40 Tasks DA-BTT-01 đến DA-BTT-40)
- **Đơn vị thực tập:** Công ty Cổ phần Giải pháp Công nghệ Giáo dục ETECHS
- **Địa chỉ:** 1079 Tạ Quang Bửu, Phường Bình Đông, TP. Hồ Chí Minh

*TP. HỒ CHÍ MINH, THÁNG 11 NĂM 2026*

---

## LỜI CẢM ƠN

Lời đầu tiên, em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến Quý Thầy, Cô Khoa Công nghệ Thông tin - Trường Đại học Công Thương TP. Hồ Chí Minh (HUIT). Trong suốt hơn 3 năm học tập và rèn luyện dưới mái trường, Quý Thầy Cô đã tận tình giảng dạy, truyền đạt cho em nền tảng kiến thức chuyên môn vững chắc về Cơ sở dữ liệu, Lập trình phân tích, Kho dữ liệu và Phương pháp luận khoa học, tạo bệ phóng vững chắc để em tự tin bước vào môi trường thực tế tại doanh nghiệp.

Em xin bày tỏ lòng biết ơn chân thành nhất đến **ThS. Phan Thị Ngọc Mai** - Giảng viên hướng dẫn học phần Thực tập nghề nghiệp. Cô đã luôn quan tâm theo sát, định hướng phương pháp triển khai và tận tình góp ý để em hoàn thiện đề tài một cách chỉn chu và đúng chuẩn mực học thuật.

Đồng thời, em xin trân trọng gửi lời cảm ơn sâu sắc đến Ban Giám đốc cùng toàn thể các anh, chị tại Công ty Cổ phần Giải pháp Công nghệ Giáo dục ETECHS đã tiếp nhận và tạo mọi điều kiện tốt nhất cho em trong suốt 10 tuần thực tập nghề nghiệp.

Đặc biệt, em xin gửi lời cảm ơn sâu sắc nhất đến **anh Lê Đức Tín** – người hướng dẫn trực tiếp tại ETECHS. Anh đã luôn tận tình chỉ dẫn, định hướng bài toán giám sát vận hành Middleware Control Tower, chia sẻ những bài học thực chiến vô giá về khai thác dữ liệu lớn, đối soát dữ liệu (Reconciliation), chuẩn hóa chất lượng dữ liệu và kỹ năng kể chuyện với dữ liệu (Data Storytelling).

Dù bản thân đã nỗ lực hết mình nhưng bản báo cáo khó tránh khỏi những khiếm khuyết. Em kính mong nhận được những lời đóng góp quý báu từ Quý Thầy Cô và các anh chị tại doanh nghiệp để bản thân ngày càng hoàn thiện hơn trên con đường trở thành một Chuyên viên Phân tích Dữ liệu (Data Analyst) chuyên nghiệp.

*TP. Hồ Chí Minh, ngày 20 tháng 11 năm 2026*  
**Sinh viên thực hiện:**  
**Bùi Tấn Thông**

---

## DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT

| Viết tắt | Thuật ngữ Tiếng Anh | Giải nghĩa Tiếng Việt |
| :---: | :--- | :--- |
| **API** | Application Programming Interface | Giao diện lập trình ứng dụng |
| **BI** | Business Intelligence | Kinh doanh thông minh / Phân tích dữ liệu doanh nghiệp |
| **CTE** | Common Table Expression | Bảng biểu thức chung trong truy vấn SQL |
| **DA** | Data Analyst | Chuyên viên phân tích dữ liệu |
| **DAX** | Data Analysis Expressions | Ngôn ngữ công thức phân tích dữ liệu trên Microsoft Power BI |
| **DQ** | Data Quality | Chất lượng dữ liệu |
| **DWH** | Data Warehouse | Kho dữ liệu phục vụ phân tích OLAP |
| **EDA** | Exploratory Data Analysis | Phân tích dữ liệu khám phá |
| **EOS** | EOS Operations Platform | Hệ thống vận hành doanh nghiệp nội bộ |
| **ETS** | ETS Education Technology Solutions | Hệ thống giáo dục và nền tảng đào tạo |
| **IQR** | Interquartile Range | Khoảng tứ phân vị phát hiện giá trị ngoại lai |
| **KPI** | Key Performance Indicator | Chỉ số đo lường hiệu suất then chốt |
| **M-Code**| Power Query M Formula Language | Ngôn ngữ chuyển đổi và làm sạch dữ liệu trong Power Query |
| **OLAP**| Online Analytical Processing | Xử lý phân tích dữ liệu trực tuyến |
| **PII** | Personally Identifiable Information | Thông tin định danh cá nhân nhạy cảm |
| **RLS** | Row-Level Security | Bảo mật phân quyền dữ liệu theo cấp hàng |
| **SLA** | Service Level Agreement | Cam kết chất lượng dịch vụ vận hành |
| **UAT** | User Acceptance Testing | Kiểm thử chấp nhận người dùng |

---

## CHƯƠNG 1: GIỚI THIỆU CHUNG ĐƠN VỊ THỰC TẬP

### 1.1. Thông tin về đơn vị thực tập
#### 1.1.1. Sơ lược về sự hình thành và phát triển của Công ty ETECHS
Công ty Cổ phần Giải pháp Công nghệ Giáo dục ETECHS (tên giao dịch quốc tế: ETECHS Education Technology Solutions Joint Stock Company) là doanh nghiệp tiên phong tại Việt Nam trong lĩnh vực cung cấp nền tảng EdTech, hệ sinh thái chuyển đổi số giáo dục và các giải pháp phân tích dữ liệu học tập thông minh.  
Trải qua quá trình hình thành và phát triển, ETECHS đã khẳng định vị thế là đối tác tin cậy của nhiều trường đại học, cao đẳng và các trung tâm đào tạo lập trình chuyên sâu trên toàn quốc. Doanh nghiệp định hướng phát triển các giải pháp học tập tích hợp mạng xã hội học thuật, ứng dụng trí tuệ nhân tạo và phân tích hành vi người học theo thời gian thực.

#### 1.1.2. Tổ chức và các lĩnh vực hoạt động của đơn vị
Công ty tập trung vào 3 mũi nhọn chiến lược:
1. Nghiên cứu và phát triển phần mềm quản lý học tập (Learning Management System - LMS) theo mô hình nhóm nhỏ (Student Pod), tăng cường tương tác đồng đẳng giữa sinh viên.
2. Xây dựng nền tảng hồ sơ năng lực số (Digital Learning Portfolio) và lộ trình phát triển kỹ năng cá nhân hóa ứng dụng AI.
3. Tư vấn kiến trúc dữ liệu giáo dục lớn, xây dựng Kho dữ liệu (Data Warehouse) và bảng điều khiển kinh doanh thông minh (Business Intelligence Dashboards) cho các nhà quản lý đào tạo.

#### 1.1.3. Cơ cấu tổ chức và phân công đội ngũ kỹ thuật 4 thành viên
Trong dự án trọng điểm xây dựng Nền tảng Tích hợp Dữ liệu Doanh nghiệp (Enterprise Data Integration & Control Tower Platform), đội ngũ kỹ thuật gồm 4 thành viên phối hợp chặt chẽ:
* **Nguyễn Kim Long (Data Analyst):** Đảm nhiệm phân hệ *User và chất lượng dữ liệu* (`datahub_users`, `profiles`, `employees`, chất lượng dữ liệu người dùng).
* **Bùi Tấn Thông (Data Analyst):** Đảm nhiệm phân hệ *Vận hành đồng bộ và cảnh báo* (`middleware_sync_runs`, `sync_steps`, `datahub_sync_logs`, `change_logs`, Control Tower snapshot 90 ngày).
* **Nguyễn Thị Anh Thư (Data Analyst):** Đảm nhiệm phân hệ *Mapping, Project/Task và đối soát dữ liệu* (`mapping_rules`, `dictionary_fields`, đối soát task/project).
* **Phạm Văn Tuấn (Backend Engineer):** Đảm nhiệm *Backend Engineering & API Export* (Swagger API, API Catalog, cơ chế xuất dữ liệu và bảo mật token).

### 1.2. Thông tin về vị trí sinh viên tham gia thực tập
- **Vị trí công tác:** Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern) thuộc Khối Kỹ thuật Dữ liệu & AI dưới sự hướng dẫn chuyên môn trực tiếp của anh Lê Đức Tín.
- **Nhiệm vụ được giao:** Đảm nhiệm trọn vẹn 40 nhiệm vụ kỹ thuật (`DA-BTT-01` đến `DA-BTT-40`) từ khảo sát bài toán vận hành, xây dựng từ điển KPI, làm sạch dữ liệu Power Query M, thiết lập CSDL DuckDB/SQLite, phân tích thống kê ngoại lai, xây dựng 12 quy tắc chất lượng dữ liệu, đối soát 2 chiều, thiết kế Star Schema, viết hơn 16 công thức DAX, xây dựng Dashboard Control Tower tương tác và thực hiện 10 ca kiểm thử UAT.

---

## CHƯƠNG 2: PHÂN TÍCH TÌNH HÌNH THỰC HIỆN ĐỀ TÀI THỰC TẬP TẠI ĐƠN VỊ

### 2.1. Phân tích đánh giá tình hình thực tế theo chủ đề thực tập tại đơn vị
Hệ sinh thái chuyển đổi số của ETECHS vận hành liên thông giữa nền tảng học tập trực tuyến (ETS), hệ thống điều hành công việc nhân sự (EOS) và Kho dữ liệu tập trung (DataHub). Để duy trì tính nhất quán dữ liệu thời gian thực giữa các hệ thống không đồng nhất về cấu trúc này, phân hệ Middleware đóng vai trò huyết mạch truyền dẫn dữ liệu.  
Tuy nhiên, hệ thống giám sát đang gặp phải các vấn đề thực tiễn:
- Thiếu bảng điều khiển quan sát tập trung thời gian thực.
- Xuất hiện hiện tượng lệch đối soát dữ liệu giữa nguồn và đích (154 trường hợp lệch).
- Thiếu bộ chỉ số KPI đo lường SLA vận hành chuẩn hóa.

### 2.2. Tiến trình thực hiện công việc chi tiết 10 tuần (40 Tasks DA-BTT-01 đến DA-BTT-40)

#### Tuần 1: Khảo sát bài toán vận hành đồng bộ, thu thập yêu cầu & xây dựng từ điển KPI
- **DA-BTT-01:** Khảo sát bài toán vận hành đồng bộ và cảnh báo -> Kết quả: Tài liệu Problem Statement 1 trang.
- **DA-BTT-02:** Thu thập yêu cầu báo cáo Control Tower -> Kết quả: Biên bản yêu cầu & Acceptance Criteria.
- **DA-BTT-03:** Xây dựng Từ điển 5 chỉ số KPI cốt lõi -> Kết quả: KPI Dictionary (Success rate, Failure rate, Throughput, Duration, Freshness).
- **DA-BTT-04:** Lập danh mục dữ liệu (Data Inventory) -> Kết quả: Data Inventory bao phủ 10 bảng nguồn.

#### Tuần 2: Quản trị dữ liệu, phân loại PII, kiểm tra file nguồn & khảo sát API Swagger
- **DA-BTT-05:** Phân loại dữ liệu và kiểm soát PII -> Kết quả: Data Classification Checklist & Masking rules.
- **DA-BTT-06:** Kiểm tra file nguồn snapshot 90 ngày (`control_tower_90d_20261120.xlsx`) -> Kết quả: Biên bản kiểm tra snapshot 6 sheets.
- **DA-BTT-07:** Khảo sát API bằng Swagger UI (`/api/docs`) -> Kết quả: API Inventory và response GET mẫu đã che dữ liệu.
- **DA-BTT-08:** Import dữ liệu vào Power BI bằng Power Query -> Kết quả: Tệp PBIX refresh thành công.

#### Tuần 3: Làm sạch và chuẩn hóa dữ liệu với Power Query M-Code
- **DA-BTT-09:** Chuẩn hóa kiểu dữ liệu datetimezone, số thực, chuỗi -> Kết quả: Query sạch kiểu dữ liệu.
- **DA-BTT-10:** Xử lý Null, Blank và trùng lặp -> Kết quả: Bảng trước/sau và nhật ký biến đổi dữ liệu.
- **DA-BTT-11:** Chuẩn hóa text và trạng thái -> Kết quả: Bảng mapping trạng thái và query chuẩn hóa.
- **DA-BTT-12:** Merge và append dữ liệu đa bảng -> Kết quả: Query kết hợp không nhân bản sai dòng.

#### Tuần 4: Xử lý API/JSON, tạo parameter nguồn & thiết lập cơ sở dữ liệu SQL cục bộ
- **DA-BTT-13:** Chuyển đổi JSON từ API thành bảng phẳng -> Kết quả: Query Table.ExpandRecordColumn.
- **DA-BTT-14:** Tạo Parameter nguồn dữ liệu động (`pDataFolder`) -> Kết quả: PBIX đổi nguồn snapshot linh hoạt.
- **DA-BTT-15:** Nạp CSV vào DuckDB và SQLite -> Kết quả: 2 CSDL cục bộ lưu trữ 19 bảng (1,131 sync runs).
- **DA-BTT-16:** Viết bộ 5 truy vấn SQL lọc dữ liệu nghiệp vụ -> Kết quả: File `sql/02_filter_queries.sql`.

#### Tuần 5: Truy vấn phân tích SQL nâng cao và đối soát dữ liệu đa công cụ
- **DA-BTT-17:** Viết truy vấn SQL tổng hợp 5 chỉ số KPI -> Kết quả: File `sql/03_kpi_aggregate_queries.sql`.
- **DA-BTT-18:** Viết truy vấn JOIN và báo cáo khóa mồ côi (Unmatched) -> Kết quả: File `sql/04_join_queries.sql`.
- **DA-BTT-19:** Sử dụng CTE và Window Functions (DENSE_RANK, LAG, Moving Avg) -> Kết quả: File `sql/05_window_and_cte_queries.sql`.
- **DA-BTT-20:** Đối chiếu số liệu 3 công cụ (SQL vs Excel vs Power BI DAX) -> Kết quả: Khớp tuyệt đối 100%.

#### Tuần 6: Thống kê mô tả, phân tích ngoại lai (Outliers) và phân khúc vận hành
- **DA-BTT-21:** Thống kê mô tả toàn diện -> Kết quả: Bảng thống kê Mean (0.46s), Median (0.39s), P99 (1.29s).
- **DA-BTT-22:** Phân tích phân bố và phát hiện 80 outliers bằng phương pháp IQR -> Kết quả: File `stat_outliers_iqr.csv`.
- **DA-BTT-23:** So sánh phân khúc theo Nguồn (ETS vs EOS) và Đối tượng (USER, TASK, PROJECT).
- **DA-BTT-24:** Xây dựng danh mục 12 quy tắc chất lượng dữ liệu -> Kết quả: `data_quality_rule_catalog.csv` (100% Passed).

#### Tuần 7: Đối soát nguồn - đích, kiểm định giả thuyết và thiết kế Star Schema
- **DA-BTT-25:** Báo cáo đối soát dữ liệu 2 chiều (Reconciliation Report) -> Bóc tách 154 bản ghi lệch, trường phone chiếm 96.20%.
- **DA-BTT-26:** Kiểm định 3 giả thuyết chiến lược có bằng chứng định lượng -> File `src/insights_generator.py`.
- **DA-BTT-27:** Xác định Grain (1 sync run per record), Fact và Dimension tables.
- **DA-BTT-28:** Thiết kế kiến trúc Kho dữ liệu Star Schema -> Xuất sơ đồ `star_schema_model.png`.

#### Tuần 8: Xây dựng Semantic Model & Thư viện công thức DAX chuyên sâu
- **DA-BTT-29:** Thiết lập quan hệ 1:* an toàn và kiểm tra Cardinality.
- **DA-BTT-30:** Tạo Date dimension liên tục 365 ngày kèm phân cấp lịch -> File `src/date_dimension.py`.
- **DA-BTT-31:** Viết bộ 8 công thức DAX cơ bản (Explicit measures với hàm DIVIDE).
- **DA-BTT-32:** Viết bộ 4 công thức DAX thời gian (MTD, PM, MoM Growth %, Rolling 7D Avg Duration).

#### Tuần 9: Viết DAX nâng cao, thiết kế Bảng điều khiển Overview & Drill-through
- **DA-BTT-33:** Viết 4 công thức DAX nâng cao xếp hạng (RANKX) và đo độ lệch SLA.
- **DA-BTT-34:** Thiết kế Trang Báo cáo Tổng quan (Overview Dashboard) với KPI cards, trend và slicers.
- **DA-BTT-35:** Thiết kế Trang Khoan sâu Chi tiết (Drill-through) tra cứu tiến trình waterfall từng bước.
- **DA-BTT-36:** Hoàn thiện trải nghiệm UX và Câu chuyện Dữ liệu điều hành 5-7 phút.

#### Tuần 10: Tối ưu hiệu năng, bảo mật RLS, UAT và nghiệm thu báo cáo
- **DA-BTT-37:** Tối ưu hóa hiệu năng Power BI (giảm render visual xuống 120-210ms).
- **DA-BTT-38:** Thiết kế phân quyền Row-Level Security (RLS) cho 3 vai trò và lịch refresh.
- **DA-BTT-39:** Thực hiện Kiểm thử UAT với 10 Test Cases -> 100% ĐẠT (PASSED).
- **DA-BTT-40:** Hoàn thiện toàn bộ sản phẩm bàn giao, script SQL, Dashboard và Báo cáo thực tập tốt nghiệp.

---

## CHƯƠNG 3: NHẬN XÉT, ĐÁNH GIÁ THỰC TRẠNG VÀ KIẾN NGHỊ

### 3.1. Nhận xét, đánh giá thực trạng trong quá trình làm việc
- **Về môi trường làm việc tại ETECHS:** Năng động, chuyên nghiệp, hỗ trợ trang thiết bị hiện đại và định hướng kỹ thuật dữ liệu tiên tiến.
- **Về kiến thức và kỹ năng tích lũy:** Sinh viên làm chủ kỹ năng SQL phân tích, Python EDA, mô hình hóa Star Schema và lập trình DAX chuyên sâu trên Power BI.
- **Đánh giá kết quả:** Hoàn thành xuất sắc 100% khối lượng công việc 40 tasks được giao.

### 3.2. Các kiến nghị
- **Đối với Nhà trường (HUIT):** Tiếp tục phát triển các học phần chuyên sâu về Kho dữ liệu hiện đại và Business Intelligence.
- **Đối với Doanh nghiệp (ETECHS):** Triển khai chính thức hệ thống Control Tower vào môi trường sản xuất (Production).

---

## KẾT LUẬN
Đề tài *"Hệ thống Giám sát Vận hành Đồng bộ Dữ liệu và Cảnh báo (Middleware Control Tower & Data Sync Analytics Platform)"* đã giải quyết trọn vẹn bài toán quan sát vận hành, đối soát dữ liệu và phân tích hiệu suất cho Công ty ETECHS. Toàn bộ 40 nhiệm vụ kỹ thuật của vai trò Data Analyst đã được thực hiện chỉn chu, chính xác và đem lại giá trị thực tiễn to lớn cho doanh nghiệp.

---

## TÀI LIỆU THAM KHẢO
1. Ralph Kimball & Margy Ross (2013), *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling (3rd ed.)*, John Wiley & Sons.
2. Alberto Ferrari & Marco Russo (2020), *The Definitive Guide to DAX: Business Intelligence with Microsoft Power BI, SQL Server Analysis Services, and Excel (2nd ed.)*, Microsoft Press.
3. DuckDB Foundation (2026), *DuckDB Documentation: Fast in-process analytical database*, https://duckdb.org/docs/.
4. Wes McKinney (2022), *Python for Data Analysis: Data Wrangling with pandas, NumPy, and Jupyter (3rd ed.)*, O'Reilly Media.
5. Microsoft Corporation (2026), *Power Query M formula language reference*, https://learn.microsoft.com/en-us/powerquery-m/.
6. Trường Đại học Công Thương TP. Hồ Chí Minh (2024), *Mẫu 11: Quy định kết cấu và hình thức trình bày Báo cáo thực tập nghề nghiệp*, Khoa Công nghệ Thông tin.
