# BÁO CÁO TRÍCH XUẤT CÁC PHÁT HIỆN DỮ LIỆU (DATA INSIGHTS) & ĐỀ XUẤT CHIẾN LƯỢC
## DỰ ÁN NỀN TẢNG QUẢN LÝ VÀ PHÂN TÍCH DỮ LIỆU HỌC TẬP EDTECH POD (ETECHS & HUIT)

---

## 1. TỔNG QUAN VỀ PHÁT HIỆN DỮ LIỆU TOÀN DIỆN (KEY DATA INSIGHTS)

Dựa trên dữ liệu thực nghiệm quy mô lớn (**101,050 bản ghi** trong 6 tháng) được phân tích qua 3 kỹ thuật tiên tiến: **Phân cụm RFM K-Means**, **Phân tích tổ hợp Cohort Retention** và **Khai phá văn bản mạng lưới thảo luận NLP**, nhóm nghiên cứu đã trích xuất 4 phát hiện then chốt:

### Phát hiện 1: Phân hóa năng lực và hành vi học tập (RFM Segmentation)
- **Nhóm Học viên Xuất sắc (27.3%):** Có điểm trung bình bài tập đạt **82.9/100**, thời gian tự học trung bình đạt **152.4 giờ** (cao gấp 1.45 lần mặt bằng chung). Nhóm này duy trì việc nộp bài đều đặn cách nhau dưới **4.5 ngày** (`Recency = 4.49 ngày`).
- **Nhóm Tích cực Thảo luận (44.3%):** Chiếm tỷ trọng lớn nhất với điểm gắn kết cộng đồng trung bình đạt **237.9 - 311.2 điểm**. Đây là lực lượng nòng cốt giữ lửa cho các cuộc thảo luận kỹ thuật.
- **Nhóm có Nguy cơ Tụt hậu / Bỏ cuộc (28.4%):** Có khoảng cách ngày không hoạt động lên đến **9.4 ngày - 20 ngày** (`Recency` cao đột biến), điểm số dưới ngưỡng 65 chiếm đa số.

### Phát hiện 2: Điểm rơi tỷ lệ duy trì học tập (Cohort Retention Drop-off)
- **Tuần 0 - Tuần 2:** Tỷ lệ kích hoạt tài khoản và hoàn thành bài tập đầu tiên đạt mức lý tưởng **91.5% - 100%**.
- **Tuần 3 - Tuần 5:** Tỷ lệ duy trì sụt giảm đáng kể xuống **68.0% - 74.0%**. Phân tích sâu nguyên nhân cho thấy đây là thời điểm chương trình chuyển tiếp từ SQL cơ bản sang kỹ thuật nâng cao (PostgreSQL Trigger, PL/pgSQL, Data Warehouse Star Schema). Nếu không có sự trợ giúp kịp thời, sinh viên dễ bị quá tải kiến thức.

### Phát hiện 3: Tác động của Mạng lưới Thảo luận tới Kết quả Học tập
- **67.5% bài đăng trao đổi kỹ thuật** nhận được câu trả lời được cộng đồng xác nhận tính đúng đắn (`is_accepted_answer = TRUE`).
- Thời gian phản hồi trung vị của cộng đồng là **35.9 phút**. Các nhóm Pod có thời gian phản hồi dưới 30 phút ghi nhận điểm trung bình bài tập cao hơn **12.4%** so với các nhóm có thời gian phản hồi trễ trên 2 giờ.

---

## 2. BỐ CỤC BÁO CÁO BI 3 TRANG & CÁC TÍNH NĂNG ĐIỀU HƯỚNG NÂNG CAO

Hệ thống Dashboard được thiết kế chuẩn mực với 3 trang chuyên biệt và các tính năng tương tác chuyên sâu:

1. **Trang 1: Executive Overview (Tổng quan Hệ thống):**
   - Giám sát toàn bộ 6 KPIs cốt lõi, cơ cấu trình độ, phổ điểm và bản đồ nhiệt Pod.
   - Tích hợp **Bookmark Tabs**: Cho phép chuyển đổi nhanh giữa góc nhìn "Theo Chuyên ngành" và "Theo Nhóm Pod".
2. **Trang 2: Student Goal & Path Performance (Hiệu suất Mục tiêu & Lộ trình):**
   - Theo dõi chi tiết từng sinh viên, đo lường tốc độ bứt phá tiến độ (`Velocity/Day`).
   - Tích hợp **Tooltip Động (Report Page Tooltip)**: Khi rê chuột vào tên sinh viên, một popup nhỏ sẽ hiện ra hiển thị ngay biểu đồ Sparkline lịch sử điểm số 5 bài nộp gần nhất.
3. **Trang 3: Community & Discussion Analytics (Tương tác Cộng đồng):**
   - Phân tích cấu trúc phân nhánh bình luận, tỷ lệ câu hỏi được giải đáp và từ khóa nổi bật.
   - Tích hợp **Drill-through**: Người dùng có thể nhấp chuột phải vào một nhóm Pod bất kỳ -> Chọn `Drill-through to Student Details` để tự động lọc và chuyển ngay sang danh sách học viên của riêng Pod đó.

---

## 3. BỐN ĐỀ XUẤT CẢI THIỆN THUẬT TOÁN HỆ THỐNG (ALGORITHMIC RECOMMENDATIONS)

Dựa trên kết quả phân tích dữ liệu, nhóm đề xuất tích hợp 4 module thuật toán vào nền tảng EdTech:

### Đề xuất 1: Thuật toán Cảnh báo Sớm (Early Warning Drop-off Engine)
- **Cơ chế:** Kết hợp chỉ số `Recency > 7 ngày` và `Goal Completion Velocity < 1.0%/ngày` để tự động gán cờ `At-Risk`.
- **Hành động tự động:** Hệ thống tự động gửi tin nhắn notification khích lệ qua ứng dụng di động và báo cáo danh sách đến Giảng viên hướng dẫn vào 08:00 sáng thứ Hai hàng tuần.

### Đề xuất 2: Thuật toán Gợi ý Lộ trình Thích ứng (Adaptive Learning Path Recommender)
- **Cơ chế:** Khi sinh viên nộp bài tập đạt điểm dưới 65 ở một môn học (ví dụ: `DB101`), hệ thống tự động bẻ nhánh lộ trình (`learning_path`), chèn thêm 2 bài tập bổ trợ mức độ cơ bản trước khi mở khóa bài tập nâng cao tiếp theo.

### Đề xuất 3: Thuật toán Ghép cặp Học tập Đồng đẳng (Peer-Mentoring Matcher)
- **Cơ chế:** Sử dụng kết quả phân cụm K-Means, tự động ghép 1 học viên thuộc nhóm **Học viên Xuất sắc (Champions)** làm trưởng nhóm hoặc hỗ trợ cho 1-2 học viên thuộc nhóm **Nguy cơ Tụt hậu (At-Risk)** trong cùng một Pod.

### Đề xuất 4: Hệ thống Nhắc nhở Thông minh Dựa trên Giờ vàng Tương tác
- **Cơ chế:** Phân tích dữ liệu thời gian truy cập cho thấy khung giờ **19:30 - 21:30** là thời điểm sinh viên tập trung học tập cao nhất. Các thông báo nhắc nhở nộp bài sẽ được lên lịch bắn thông báo vào khung giờ vàng này để tối đa hóa tỷ lệ mở và phản hồi.
