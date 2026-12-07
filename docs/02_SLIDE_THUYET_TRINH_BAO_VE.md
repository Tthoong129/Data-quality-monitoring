# KỊCH BẢN VÀ NỘI DUNG 15 SLIDE BÁO CÁO BẢO VỆ THỰC TẬP TỐT NGHIỆP
## ĐỀ TÀI: NỀN TẢNG QUẢN LÝ DỮ LIỆU & PHÂN TÍCH HỌC TẬP THÔNG MINH (SMART EDTECH POD & LEARNING ANALYTICS PLATFORM)
- **Đơn vị thực tập:** Công ty Cổ phần Giải pháp Công nghệ Giáo dục ETECHS
- **Cơ sở đào tạo:** Trường Đại học Công Thương TP.HCM (HUIT) - Khoa Công nghệ Thông tin
- **Người hướng dẫn doanh nghiệp:** Anh Lê Đức Tín (Senior Solution Architect)
- **Thời lượng thuyết trình:** 20 phút (Phân chia đồng đều cho 3 thành viên)

---

### PHẦN 1: MỞ ĐẦU & TỔNG QUAN HỆ THỐNG (00:00 - 03:00) - BÙI TẤN THÔNG (LEADER)

#### SLIDE 1: TRANG TIÊU ĐỀ & GIỚI THIỆU
- Tiêu đề đề tài: Nền tảng Quản lý Học tập Nhóm và Phân tích Dữ liệu Thông minh (Smart EdTech Pod & Learning Analytics Platform).
- Sinh viên thực hiện: Bùi Tấn Thông (MSSV: 2001210999 - Lớp 14DHTH09)
- Vị trí thực tập: Chuyên viên Phân tích Dữ liệu (Data Analyst Intern)
- Đơn vị thực tập: Công ty Cổ phần Giải pháp Công nghệ Giáo dục ETECHS
- Người hướng dẫn doanh nghiệp: Anh Lê Đức Tín (Senior Solution Architect)

#### SLIDE 2: BỐI CẢNH & BÀI TOÁN TẠI ETECHS
- **Vấn đề thực tế:** Quản lý mô hình học tập theo nhóm nhỏ (Pod) phân tán, thiếu cơ chế lưu vết lịch sử tiến độ chi tiết, thiếu hệ thống đo lường hiệu suất học viên theo thời gian thực.
- **Mục tiêu dự án:**
  - Chuẩn hóa CSDL quan hệ 3NF kết hợp kiểm toán dữ liệu lớn bằng JSONB.
  - Xây dựng tầng Mapping đồng bộ 2 chiều và Pipeline nạp hàng ngàn bản ghi thực nghiệm.
  - Cung cấp Data Mart phân tích đa chiều và Dashboard trực quan hóa Power BI.

#### SLIDE 3: KIẾN TRÚC TỔNG THỂ 6 KHỐI (SYSTEM ARCHITECTURE)
- **Sơ đồ phân tầng:**
  - Layer 1 (Storage): PostgreSQL 18 chuẩn 3NF + 8 Bảng Audit Log JSONB.
  - Layer 2 (Data Access): Python Pydantic V2 DTO (`snake_case` $\Leftrightarrow$ `camelCase`).
  - Layer 3 (ETL & Simulation Engine): Faker generator + Giả lập giao dịch UPDATE/DELETE.
  - Layer 4 (OLAP & Data Mart): SQL Views, Recursive CTE, Window Functions, JSONB operators.
  - Layer 5 (Business Intelligence): Power BI Star Schema + 27 Measures DAX.

---

### PHẦN 2: KIẾN TRÚC DỮ LIỆU & AUDIT LOGGING (03:00 - 08:00) - BÙI TẤN THÔNG

#### SLIDE 4: MÔ HÌNH THỰC THỂ QUAN HỆ ERD (8 BẢNG NGHIỆP VỤ 3NF)
- Trình bày mối quan hệ 1-N: Pod $\rightarrow$ Profile $\rightarrow$ Path $\rightarrow$ Goal; Post $\rightarrow$ Comment (đa cấp); Path $\rightarrow$ Assignment $\rightarrow$ Submission.
- Các ràng buộc bảo vệ tính toàn vẹn: PK, FK (CASCADE/SET NULL), CHECK (tiến độ 0-100%, điểm 0-100), UNIQUE (email, student_code).

#### SLIDE 5: QUY ƯỚC ĐÁNH MÃ ĐỊNH DANH: `[PREFIX]_[YYMM]_[SEQ6]`
- Cơ chế giải thuật: Tiền tố nghiệp vụ + Năm Tháng + Số tự tăng 6 chữ số zero-padded.
- Bảng sequence helper `sys_id_sequences` kết hợp `FOR UPDATE` (Row-Level Locking) ngăn ngừa triệt để Race Condition trong môi trường nhiều người dùng đồng thời.
- Ví dụ: `POD_2611_000001`, `LP_2611_000001`, `LG_2611_000001`, `PST_2611_000001`.

#### SLIDE 6: KỸ THUẬT LƯU VẾT KIỂM TOÁN TỰ ĐỘNG (AUDIT LOG JSONB)
- Cơ chế Triggers PL/pgSQL tự động:
  - `BEFORE INSERT`: Tự sinh ID nếu client không truyền.
  - `BEFORE UPDATE`: Cập nhật `updated_at = CURRENT_TIMESTAMP`.
  - `AFTER INSERT / UPDATE / DELETE`: Tự động trích xuất `old_data`, `new_data`, và mảng `changed_fields` dạng JSONB.
- Đặc điểm thiết kế: Cấu trúc bảng log độc lập, không bị ảnh hưởng khi bảng nghiệp vụ bổ sung thêm cột mới.

---

### PHẦN 3: TẦNG MAPPING & PIPELINE ETL GIẢ LẬP (08:00 - 13:00) - THÀNH VIÊN 2

#### SLIDE 7: LỚP ÁNH XẠ CHUẨN HÓA DỮ LIỆU (ORM / DTO MAPPING)
- Thách thức: Database dùng `snake_case` (`student_code`, `progress_percent`), Backend/Frontend API dùng `camelCase` (`studentCode`, `progressPercent`).
- Giải pháp: Pydantic V2 với `populate_by_name = True`, phương thức `to_db_dict()` và `from_db_record()`.

#### SLIDE 8: CƠ CHẾ DATA VALIDATION CHẶT CHẼ
- Kiểm tra hợp lệ bằng Regex: Mã ID chuẩn, Email hợp lệ, Số điện thoại di động Việt Nam (+84 / 09x).
- Kiểm tra logic nghiệp vụ: Trạng thái `graded` bắt buộc phải có điểm và thời gian chấm; hạn nộp `due_date` phải sau ngày tạo.

#### SLIDE 9: PIPELINE ETL FAKER & KỊCH BẢN SIMULATION
- Sinh dữ liệu phân tầng hợp lý: 20 Pods, 200 Học viên, 350 Lộ trình, 1,200 Mục tiêu, 700 Bài đăng, 2,200 Bình luận, 250 Bài tập, 1,289 Bài nộp (Tổng cộng 6,209 bản ghi).
- **Simulation Engine:** Chạy hàng loạt giao dịch UPDATE tiến độ, chấm điểm, sửa bài và DELETE comment để kích hoạt Triggers Khối 2 đẻ hơn 4,000 bản ghi lịch sử vào 8 bảng `_LOG`.

---

### PHẦN 4: TẦNG TRUY VẤN DATA MART & DASHBOARD POWER BI (13:00 - 18:00) - THÀNH VIÊN 3

#### SLIDE 10: TẦNG TRUY VẤN DATA MART VỚI SQL NÂNG CAO
- **Recursive CTE:** Phân tích cây bình luận đa cấp lồng nhau cha-con, tính độ sâu thảo luận (`depth_level`) và đường dẫn luồng (`thread_path`).
- **Window Functions:** `ROW_NUMBER()`, `DENSE_RANK()` xếp hạng học lực học viên trong nội bộ từng Pod, `NTILE(4)` phân chia nhóm năng lực.

#### SLIDE 11: KHAI THÁC TOÁN TỬ JSONB ĐO LƯỜNG VẬN TỐC HỌC TẬP
- Sử dụng toán tử `->>` bóc tách tiến độ cũ (`old_data->>'progress_percent'`) và tiến độ mới (`new_data->>'progress_percent'`).
- Kết hợp `LAG()` tính toán Vận tốc học tập (Learning Velocity = Điểm tiến độ tăng / Khoảng cách ngày), phát hiện bứt phá học tập hoặc gian lận.

#### SLIDE 12: MÔ HÌNH DỮ LIỆU ĐA CHIỀU STAR SCHEMA
- Trình bày kiến trúc Fact & Dimension tối ưu cho OLAP trong Power BI.
- Fact Tables: `Fact_GoalProgress`, `Fact_Submissions`, `Fact_CommunityActivity`.
- Dimension Tables: `Dim_Student`, `Dim_Pod`, `Dim_Date`, `Dim_Assignment`.

#### SLIDE 13: BỘ CHỈ SỐ DAX & DEMO 4 TRANG DASHBOARD POWER BI
- **27 Measures DAX:** Tỷ lệ hoàn thành mục tiêu, Điểm tương tác cộng đồng ($3 \times \text{Post} + 2 \times \text{Comment} + \text{Upvote}$), Time Intelligence MoM %, Xếp hạng học viên, Cảnh báo học viên rủi ro (At-Risk).
- Demo 4 trang Dashboard:
  - Trang 1: Executive Overview (Ban Quản lý ETECHS)
  - Trang 2: Student Progress & Goal Tracking (Học viên & Mentor)
  - Trang 3: Community & Social Discussion Hub (Tương tác Pod)
  - Trang 4: Assignment Grading & Audit Trail Analysis (Kiểm toán tiến độ)

---

### PHẦN 5: TỔNG KẾT & TRẢ LỜI PHẢN BIỆN (18:00 - 20:00) - CẢ NHÓM

#### SLIDE 14: KẾT QUẢ ĐẠT ĐƯỢC & ĐÁNH GIÁ TẠI ETECHS
- Bàn giao đầy đủ 100% 6 khối sản phẩm chạy thực tế.
- Được Mentor doanh nghiệp (Anh Lê Đức Tín) đánh giá cao về tính chuẩn hóa, giải quyết bài toán kiểm toán minh bạch và khả năng mở rộng.

#### SLIDE 15: LỜI CẢM ƠN & Q&A
- Lời cảm ơn Quý Thầy Cô Khoa CNTT - HUIT và Ban Lãnh đạo Công ty ETECHS.
- Sẵn sàng lắng nghe nhận xét và trả lời câu hỏi của Hội đồng phản biện.
