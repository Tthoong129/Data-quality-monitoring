# KHỐI 1: KIẾN TRÚC CƠ SỞ DỮ LIỆU & QUY ƯỚC ĐÁNH MÃ
## ERD + DATA DICTIONARY + ID CONVENTION (CHUẨN 3NF & AUDIT LOGGING)

---

## 1. MÔ HÌNH THỰC THỂ QUAN HỆ TOÀN DIỆN (ERD)

Hệ thống bao gồm **8 bảng nghiệp vụ chuẩn 3NF** và **8 bảng lưu vết kiểm toán (Audit Log) theo quan hệ 1 - Nhiều (1 - *)**.

### 1.1. Sơ đồ Mermaid ERD - 8 Bảng Nghiệp Vụ Gốc

```mermaid
erDiagram
    STUDENT_POD ||--o{ LEARNING_PROFILE : "chứa các học viên (1 - N)"
    STUDENT_POD ||--o{ POST : "không gian chia sẻ bài viết (1 - N)"
    LEARNING_PROFILE ||--o{ LEARNING_PATH : "sở hữu lộ trình (1 - N)"
    LEARNING_PROFILE ||--o{ LEARNING_GOAL : "thiết lập mục tiêu (1 - N)"
    LEARNING_PROFILE ||--o{ POST : "tác giả bài đăng (1 - N)"
    LEARNING_PROFILE ||--o{ POST_COMMENT : "bình luận thảo luận (1 - N)"
    LEARNING_PROFILE ||--o{ ASSIGNMENT_SUBMISSION : "nộp bài tập (1 - N)"
    
    LEARNING_PATH ||--o{ LEARNING_GOAL : "bao gồm các mục tiêu (1 - N)"
    LEARNING_PATH ||--o{ ASSIGNMENT : "chứa các bài tập đánh giá (1 - N)"
    
    POST ||--o{ POST_COMMENT : "có các bình luận (1 - N)"
    POST_COMMENT ||--o{ POST_COMMENT : "bình luận đa cấp / phản hồi cha-con (1 - N)"
    
    ASSIGNMENT ||--o{ ASSIGNMENT_SUBMISSION : "nhận các bài nộp (1 - N)"

    STUDENT_POD {
        VARCHAR(20) id PK "Mã nhóm: POD_YYMM_SEQ6"
        VARCHAR(150) pod_name "Tên nhóm học tập"
        TEXT description "Mô tả mục tiêu nhóm"
        VARCHAR(20) mentor_id "Cố vấn phụ trách (nếu có)"
        INT max_members "Số lượng thành viên tối đa (mặc định 10)"
        VARCHAR(32) pod_status "active | archived | pending"
        TIMESTAMP created_at "Thời điểm tạo nhóm"
        TIMESTAMP updated_at "Thời điểm cập nhật"
    }

    LEARNING_PROFILE {
        VARCHAR(20) id PK "Mã hồ sơ: LP_YYMM_SEQ6"
        VARCHAR(20) pod_id FK "Thuộc nhóm học tập"
        VARCHAR(50) student_code "Mã số sinh viên (VD: 2001210123)"
        VARCHAR(150) full_name "Họ và tên học viên"
        VARCHAR(150) email "Địa chỉ email (Unique)"
        VARCHAR(20) phone "Số điện thoại liên hệ"
        VARCHAR(50) current_level "Trình độ hiện tại (Beginner | Intermediate | Advanced)"
        VARCHAR(100) target_field "Lĩnh vực hướng tới (Web Dev | Data Eng | AI)"
        NUMERIC total_study_hours "Tổng số giờ tích lũy"
        VARCHAR(32) profile_status "active | graduated | suspended"
        TIMESTAMP created_at "Thời điểm tạo hồ sơ"
        TIMESTAMP updated_at "Thời điểm cập nhật"
    }

    LEARNING_PATH {
        VARCHAR(20) id PK "Mã lộ trình: PTH_YYMM_SEQ6"
        VARCHAR(20) profile_id FK "Thuộc hồ sơ học viên"
        VARCHAR(255) title "Tiêu đề lộ trình học"
        TEXT description "Mô tả chi tiết mục tiêu lộ trình"
        VARCHAR(100) category "Danh mục chuyên môn"
        VARCHAR(32) difficulty_level "beginner | intermediate | advanced"
        INT estimated_hours "Ước tính số giờ cần hoàn thành"
        VARCHAR(32) path_status "active | completed | paused"
        TIMESTAMP created_at "Thời điểm tạo"
        TIMESTAMP updated_at "Thời điểm cập nhật"
    }

    LEARNING_GOAL {
        VARCHAR(20) id PK "Mã mục tiêu: LG_YYMM_SEQ6"
        VARCHAR(20) profile_id FK "Thuộc hồ sơ học viên"
        VARCHAR(20) path_id FK "Thuộc lộ trình (tùy chọn)"
        VARCHAR(255) title "Tên mục tiêu cụ thể"
        VARCHAR(100) subject_code "Mã môn học / chuyên đề"
        DATE target_date "Ngày mục tiêu dự kiến hoàn thành"
        NUMERIC progress_percent "Tiến độ đạt được (0.00 -> 100.00)"
        NUMERIC target_score "Điểm số mục tiêu (Thang 100)"
        VARCHAR(32) goal_status "active | completed | overdue | cancelled"
        TEXT detail "Chi tiết yêu cầu và ghi chú"
        TIMESTAMP created_at "Thời điểm tạo"
        TIMESTAMP updated_at "Thời điểm cập nhật"
    }

    POST {
        VARCHAR(20) id PK "Mã bài viết: PST_YYMM_SEQ6"
        VARCHAR(20) profile_id FK "Tác giả bài viết"
        VARCHAR(20) pod_id FK "Đăng trong nhóm Pod (tùy chọn)"
        VARCHAR(255) title "Tiêu đề bài viết"
        TEXT body "Nội dung chi tiết bài viết"
        VARCHAR(32) post_type "discussion | question | resource | showcase"
        VARCHAR(32) visibility "network | pod | public | private"
        VARCHAR(32) post_status "published | draft | archived"
        TIMESTAMP created_at "Thời điểm đăng bài"
        TIMESTAMP updated_at "Thời điểm cập nhật"
    }

    POST_COMMENT {
        VARCHAR(20) id PK "Mã bình luận: CMT_YYMM_SEQ6"
        VARCHAR(20) post_id FK "Thuộc bài viết nào"
        VARCHAR(20) profile_id FK "Người viết bình luận"
        VARCHAR(20) parent_comment_id FK "Bình luận cha (hỗ trợ đa cấp)"
        TEXT body "Nội dung bình luận"
        VARCHAR(32) comment_status "published | hidden | deleted"
        INT upvote_count "Số lượt yêu thích / tán thành"
        TIMESTAMP created_at "Thời điểm bình luận"
        TIMESTAMP updated_at "Thời điểm cập nhật"
    }

    ASSIGNMENT {
        VARCHAR(20) id PK "Mã bài tập: ASN_YYMM_SEQ6"
        VARCHAR(20) path_id FK "Thuộc lộ trình học tập"
        VARCHAR(20) created_by_profile_id FK "Mentor / Giảng viên tạo đề"
        VARCHAR(255) title "Tên bài tập thực hành"
        TEXT description "Yêu cầu chi tiết bài nộp"
        NUMERIC max_score "Điểm tối đa (Thang 100)"
        NUMERIC weight_percent "Trọng số bài tập trong môn (%)"
        TIMESTAMP due_date "Hạn chót nộp bài"
        VARCHAR(32) assignment_status "published | closed | draft"
        TIMESTAMP created_at "Thời điểm giao bài"
        TIMESTAMP updated_at "Thời điểm cập nhật"
    }

    ASSIGNMENT_SUBMISSION {
        VARCHAR(20) id PK "Mã bài nộp: SUB_YYMM_SEQ6"
        VARCHAR(20) assignment_id FK "Thuộc bài tập nào"
        VARCHAR(20) profile_id FK "Học viên nộp bài"
        VARCHAR(500) submission_url "Đường link Github / Drive bài làm"
        TEXT submission_body "Mô tả tóm tắt giải pháp"
        NUMERIC score "Điểm số đạt được (0 -> 100)"
        TEXT feedback "Nhận xét chi tiết từ Mentor"
        VARCHAR(32) submission_status "submitted | graded | rejected | resubmitted"
        TIMESTAMP submitted_at "Thời điểm nộp bài"
        TIMESTAMP graded_at "Thời điểm chấm bài"
        TIMESTAMP created_at "Thời điểm tạo bản ghi"
        TIMESTAMP updated_at "Thời điểm cập nhật"
    }
```

### 1.2. Mô hình Kiểm toán Lịch sử (1 - * Audit Logging Architecture)

Mỗi bảng nghiệp vụ đều sở hữu một bảng `_log` tương ứng lưu trữ toàn bộ các phiên bản trạng thái lịch sử:
- `student_pod` =====> `student_pod_log`
- `learning_profile` =====> `learning_profile_log`
- `learning_path` =====> `learning_path_log`
- `learning_goal` =====> `learning_goal_log`
- `post` =====> `post_log`
- `post_comment` =====> `post_comment_log`
- `assignment` =====> `assignment_log`
- `assignment_submission` =====> `assignment_submission_log`

**Cấu trúc thống nhất của bảng Audit Log:**
Mỗi bảng `_log` sở hữu:
1. `log_id BIGSERIAL PRIMARY KEY`: Khóa tự tăng vật lý.
2. `record_id VARCHAR(20) NOT NULL`: Tham chiếu trực tiếp đến khóa chính của bản ghi bị thay đổi (Kèm Index B-Tree).
3. `action VARCHAR(10) NOT NULL`: Hành động (`INSERT`, `UPDATE`, `DELETE`).
4. `old_data JSONB NULL`: Snapshot trạng thái trước khi thay đổi (NULL nếu là INSERT).
5. `new_data JSONB NULL`: Snapshot trạng thái sau khi thay đổi (NULL nếu là DELETE).
6. `changed_fields JSONB NULL`: Mảng JSON các cột bị sửa đổi, ví dụ: `["progress_percent", "goal_status"]`.
7. `changed_by VARCHAR(50) DEFAULT CURRENT_USER`: Định danh User DB / Service thực hiện thay đổi.
8. `logged_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP`: Thời điểm chính xác của giao dịch.
9. Các cột bản sao nghiệp vụ trực tiếp (Direct Snapshot Columns) để hỗ trợ truy vấn tức thời không cần parse JSONB khi cần tối ưu hiệu năng.

---

## 2. QUY ƯỚC ĐẶT MÃ ĐỊNH DANH KINH DOANH (ID CONVENTION)

### 2.1. Cấu trúc chuẩn: `[PREFIX]_[YYMM]_[SEQ6]`
Tất cả các khóa chính nghiệp vụ sử dụng định dạng mã có ý nghĩa kinh doanh (Human-readable Business Key):

$$\text{ID} = \text{[PREFIX]} \text{\_} \text{[YYMM]} \text{\_} \text{[SEQ6]}$$

- **`[PREFIX]`**: Tiền tố viết tắt của thực thể nghiệp vụ (2 đến 4 ký tự viết hoa).
- **`[YYMM]`**: 4 chữ số biểu diễn 2 số cuối của năm (`YY`) và 2 số của tháng (`MM`) tại thời điểm tạo bản ghi. Ví dụ: Tháng 11 năm 2026 $\rightarrow$ `2611`.
- **`[SEQ6]`**: 6 chữ số tự tăng (zero-padded) chạy từ `000001` đến `999999` trong chu kỳ mỗi tháng cho từng thực thể.

### 2.2. Bảng Tiền Tố (Prefix Registry) & Ví Dụ Mẫu

| STT | Thực thể nghiệp vụ | Tiền tố | Độ dài ID | Ví dụ thực tế | Ý nghĩa |
|:---:|---|:---:|:---:|---|---|
| 1 | `student_pod` | **POD** | 15 ký tự | `POD_2611_000001` | Nhóm học tập số 1 tạo tháng 11/2026 |
| 2 | `learning_profile` | **LP** | 14 ký tự | `LP_2611_000001` | Hồ sơ học viên số 1 tạo tháng 11/2026 |
| 3 | `learning_path` | **PTH** | 15 ký tự | `PTH_2611_000001` | Lộ trình học tập số 1 tạo tháng 11/2026 |
| 4 | `learning_goal` | **LG** | 14 ký tự | `LG_2611_000001` | Mục tiêu học tập số 1 tạo tháng 11/2026 |
| 5 | `post` | **PST** | 15 ký tự | `PST_2611_000001` | Bài đăng thảo luận số 1 tạo tháng 11/2026 |
| 6 | `post_comment` | **CMT** | 15 ký tự | `CMT_2611_000001` | Bình luận học tập số 1 tạo tháng 11/2026 |
| 7 | `assignment` | **ASN** | 15 ký tự | `ASN_2611_000001` | Bài tập giao số 1 tạo tháng 11/2026 |
| 8 | `assignment_submission`| **SUB** | 15 ký tự | `SUB_2611_000001` | Bài nộp của học viên số 1 tạo tháng 11/2026 |

### 2.3. Cơ chế Đảm bảo Tính Toàn Vẹn & Không Trùng Lặp (Concurrency-Safe)
- Quản lý sequence bằng bảng metadata chuyên dụng `sys_id_sequences (prefix VARCHAR, yymm VARCHAR, current_val INT)`.
- Sử dụng mệnh đề `FOR UPDATE` trong Function sinh mã để khóa bản ghi sequence hàng đơn (Row-Level Locking), ngăn chặn triệt để hiện tượng Race Condition khi có nhiều client insert cùng một millisecond.

---

## 3. TỪ ĐIỂN DỮ LIỆU CHI TIẾT (DATA DICTIONARY)

### 3.1. Bảng `student_pod` (Nhóm Học Tập)
| Tên thuộc tính | Kiểu dữ liệu | Kích thước | Nullable | Khóa | Ràng buộc / Mặc định | Ý nghĩa nghiệp vụ |
|---|---|---|:---:|:---:|---|---|
| `id` | VARCHAR | 20 | NO | **PK** | UNIQUE, Format `POD_YYMM_SEQ6` | Mã nhóm học tập duy nhất |
| `pod_name` | VARCHAR | 150 | NO | | NOT EMPTY | Tên nhóm học tập |
| `description` | TEXT | | YES | | | Mục tiêu / phương châm của nhóm |
| `mentor_id` | VARCHAR | 20 | YES | | | Mã người hướng dẫn phụ trách |
| `max_members` | INT | | NO | | DEFAULT 10, CHECK (`max_members` > 0) | Sĩ số tối đa của Pod |
| `pod_status` | VARCHAR | 32 | NO | | DEFAULT 'active', CHECK in ('active', 'archived', 'pending') | Trạng thái hoạt động của nhóm |
| `created_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày giờ thành lập Pod |
| `updated_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày giờ cập nhật thông tin |

### 3.2. Bảng `learning_profile` (Hồ Sơ Học Viên)
| Tên thuộc tính | Kiểu dữ liệu | Kích thước | Nullable | Khóa | Ràng buộc / Mặc định | Ý nghĩa nghiệp vụ |
|---|---|---|:---:|:---:|---|---|
| `id` | VARCHAR | 20 | NO | **PK** | UNIQUE, Format `LP_YYMM_SEQ6` | Mã hồ sơ học viên duy nhất |
| `pod_id` | VARCHAR | 20 | YES | **FK** | FK $\rightarrow$ `student_pod(id)` ON DELETE SET NULL | Pod sinh viên đang sinh hoạt |
| `student_code` | VARCHAR | 50 | NO | | UNIQUE | Mã số sinh viên chính quy |
| `full_name` | VARCHAR | 150 | NO | | NOT EMPTY | Họ và tên đầy đủ học viên |
| `email` | VARCHAR | 150 | NO | | UNIQUE, CHECK email format | Email liên lạc học tập |
| `phone` | VARCHAR | 20 | YES | | | Số điện thoại di động |
| `current_level`| VARCHAR | 50 | NO | | DEFAULT 'Beginner', CHECK in ('Beginner', 'Intermediate', 'Advanced') | Trình độ năng lực hiện tại |
| `target_field` | VARCHAR | 100 | NO | | | Chuyên ngành hướng tới |
| `total_study_hours`| NUMERIC | 8,2 | NO | | DEFAULT 0.00, CHECK (>= 0) | Tổng số giờ tích lũy học tập |
| `profile_status` | VARCHAR | 32 | NO | | DEFAULT 'active', CHECK in ('active', 'graduated', 'suspended') | Trạng thái học vụ của hồ sơ |
| `created_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Thời điểm mở hồ sơ |
| `updated_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Thời điểm cập nhật hồ sơ |

### 3.3. Bảng `learning_path` (Lộ Trình Học Tập)
| Tên thuộc tính | Kiểu dữ liệu | Kích thước | Nullable | Khóa | Ràng buộc / Mặc định | Ý nghĩa nghiệp vụ |
|---|---|---|:---:|:---:|---|---|
| `id` | VARCHAR | 20 | NO | **PK** | UNIQUE, Format `PTH_YYMM_SEQ6` | Mã lộ trình học tập |
| `profile_id` | VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `learning_profile(id)` ON DELETE CASCADE | Học viên sở hữu lộ trình |
| `title` | VARCHAR | 255 | NO | | | Tên lộ trình đào tạo |
| `description` | TEXT | | YES | | | Mô tả chi tiết lộ trình |
| `category` | VARCHAR | 100 | NO | | | Nhóm kiến thức kỹ năng |
| `difficulty_level`| VARCHAR | 32| NO | | DEFAULT 'beginner', CHECK in ('beginner', 'intermediate', 'advanced') | Độ khó lộ trình |
| `estimated_hours`| INT | | NO | | DEFAULT 40, CHECK (> 0) | Ước tính giờ học yêu cầu |
| `path_status` | VARCHAR | 32 | NO | | DEFAULT 'active', CHECK in ('active', 'completed', 'paused') | Trạng thái lộ trình |
| `created_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày khởi tạo lộ trình |
| `updated_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày cập nhật |

### 3.4. Bảng `learning_goal` (Mục Tiêu Học Tập)
| Tên thuộc tính | Kiểu dữ liệu | Kích thước | Nullable | Khóa | Ràng buộc / Mặc định | Ý nghĩa nghiệp vụ |
|---|---|---|:---:|:---:|---|---|
| `id` | VARCHAR | 20 | NO | **PK** | UNIQUE, Format `LG_YYMM_SEQ6` | Mã mục tiêu học tập |
| `profile_id` | VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `learning_profile(id)` ON DELETE CASCADE | Học viên thiết lập mục tiêu |
| `path_id` | VARCHAR | 20 | YES | **FK** | FK $\rightarrow$ `learning_path(id)` ON DELETE SET NULL | Lộ trình chứa mục tiêu (nếu có) |
| `title` | VARCHAR | 255 | NO | | | Tên mục tiêu học tập cụ thể |
| `subject_code` | VARCHAR | 100 | YES | | | Mã môn học hoặc học phần |
| `target_date` | DATE | | YES | | | Ngày dự kiến hoàn thành |
| `progress_percent`| NUMERIC | 5,2 | NO | | DEFAULT 0.00, CHECK (>= 0 AND <= 100) | Tiến độ đạt được (%) |
| `target_score` | NUMERIC | 5,2 | YES | | DEFAULT 85.00, CHECK (>= 0 AND <= 100) | Điểm số kỳ vọng (Thang 100) |
| `goal_status` | VARCHAR | 32 | NO | | DEFAULT 'active', CHECK in ('active', 'completed', 'overdue', 'cancelled') | Trạng thái mục tiêu |
| `detail` | TEXT | | YES | | | Ghi chú & điều kiện hoàn thành |
| `created_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày tạo mục tiêu |
| `updated_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày cập nhật tiến độ |

### 3.5. Bảng `post` (Bài Đăng Thảo Luận)
| Tên thuộc tính | Kiểu dữ liệu | Kích thước | Nullable | Khóa | Ràng buộc / Mặc định | Ý nghĩa nghiệp vụ |
|---|---|---|:---:|:---:|---|---|
| `id` | VARCHAR | 20 | NO | **PK** | UNIQUE, Format `PST_YYMM_SEQ6` | Mã bài viết duy nhất |
| `profile_id` | VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `learning_profile(id)` ON DELETE CASCADE | Tác giả bài đăng |
| `pod_id` | VARCHAR | 20 | YES | **FK** | FK $\rightarrow$ `student_pod(id)` ON DELETE SET NULL | Nhóm học tập liên kết |
| `title` | VARCHAR | 255 | YES | | | Tiêu đề bài thảo luận |
| `body` | TEXT | | NO | | NOT EMPTY | Nội dung bài viết |
| `post_type` | VARCHAR | 32 | NO | | DEFAULT 'discussion', CHECK in ('discussion', 'question', 'resource', 'showcase') | Thể loại bài đăng |
| `visibility` | VARCHAR | 32 | NO | | DEFAULT 'network', CHECK in ('public', 'network', 'pod', 'private') | Phạm vi hiển thị bài viết |
| `post_status` | VARCHAR | 32 | NO | | DEFAULT 'published', CHECK in ('published', 'draft', 'archived') | Trạng thái công bố |
| `created_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày giờ đăng bài |
| `updated_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày giờ sửa bài |

### 3.6. Bảng `post_comment` (Bình Luận Đa Cấp)
| Tên thuộc tính | Kiểu dữ liệu | Kích thước | Nullable | Khóa | Ràng buộc / Mặc định | Ý nghĩa nghiệp vụ |
|---|---|---|:---:|:---:|---|---|
| `id` | VARCHAR | 20 | NO | **PK** | UNIQUE, Format `CMT_YYMM_SEQ6` | Mã bình luận duy nhất |
| `post_id` | VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `post(id)` ON DELETE CASCADE | Bài viết được phản hồi |
| `profile_id` | VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `learning_profile(id)` ON DELETE CASCADE | Người bình luận |
| `parent_comment_id`| VARCHAR | 20 | YES | **FK** | FK $\rightarrow$ `post_comment(id)` ON DELETE CASCADE | Bình luận cha (đệ quy đa cấp) |
| `body` | TEXT | | NO | | NOT EMPTY | Nội dung phản hồi |
| `comment_status` | VARCHAR | 32 | NO | | DEFAULT 'published', CHECK in ('published', 'hidden', 'deleted') | Trạng thái bình luận |
| `upvote_count` | INT | | NO | | DEFAULT 0, CHECK (>= 0) | Số lượt thích bình luận |
| `created_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày giờ gửi phản hồi |
| `updated_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày giờ chỉnh sửa |

### 3.7. Bảng `assignment` (Bài Tập & Nhiệm Vụ Đánh Giá)
| Tên thuộc tính | Kiểu dữ liệu | Kích thước | Nullable | Khóa | Ràng buộc / Mặc định | Ý nghĩa nghiệp vụ |
|---|---|---|:---:|:---:|---|---|
| `id` | VARCHAR | 20 | NO | **PK** | UNIQUE, Format `ASN_YYMM_SEQ6` | Mã bài tập duy nhất |
| `path_id` | VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `learning_path(id)` ON DELETE CASCADE | Lộ trình áp dụng bài tập |
| `created_by_profile_id`| VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `learning_profile(id)` | Giảng viên / Mentor giao bài |
| `title` | VARCHAR | 255 | NO | | | Tên đề bài tập |
| `description` | TEXT | | NO | | | Yêu cầu bài làm và rubric chấm |
| `max_score` | NUMERIC | 5,2 | NO | | DEFAULT 100.00, CHECK (> 0) | Thang điểm tối đa |
| `weight_percent` | NUMERIC | 5,2 | NO | | DEFAULT 20.00, CHECK (>= 0 AND <= 100) | Trọng số % bài tập |
| `due_date` | TIMESTAMP | | NO | | | Hạn nộp bài tập |
| `assignment_status`| VARCHAR | 32 | NO | | DEFAULT 'published', CHECK in ('published', 'closed', 'draft') | Tình trạng mở nộp bài |
| `created_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày giao bài |
| `updated_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày cập nhật |

### 3.8. Bảng `assignment_submission` (Bài Nộp Của Học Viên)
| Tên thuộc tính | Kiểu dữ liệu | Kích thước | Nullable | Khóa | Ràng buộc / Mặc định | Ý nghĩa nghiệp vụ |
|---|---|---|:---:|:---:|---|---|
| `id` | VARCHAR | 20 | NO | **PK** | UNIQUE, Format `SUB_YYMM_SEQ6` | Mã bài nộp học viên |
| `assignment_id` | VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `assignment(id)` ON DELETE CASCADE | Bài tập được nộp |
| `profile_id` | VARCHAR | 20 | NO | **FK** | FK $\rightarrow$ `learning_profile(id)` ON DELETE CASCADE | Học viên nộp bài |
| `submission_url` | VARCHAR | 500 | YES | | | Link nộp bài (Github, Drive) |
| `submission_body`| TEXT | | YES | | | Lời giải thích, tóm tắt bài làm |
| `score` | NUMERIC | 5,2 | YES | | CHECK (`score` IS NULL OR (`score` >= 0 AND `score` <= 100)) | Điểm số được chấm |
| `feedback` | TEXT | | YES | | | Nhận xét đánh giá của Mentor |
| `submission_status`| VARCHAR | 32 | NO | | DEFAULT 'submitted', CHECK in ('submitted', 'graded', 'rejected', 'resubmitted') | Tiến trình chấm bài |
| `submitted_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Thời điểm nộp bài |
| `graded_at` | TIMESTAMP | | YES | | | Thời điểm hoàn tất chấm điểm |
| `created_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày tạo bản ghi |
| `updated_at` | TIMESTAMP | | NO | | DEFAULT CURRENT_TIMESTAMP | Ngày cập nhật |

---

## 4. TỪ ĐIỂN DỮ LIỆU CÁC BẢNG LỊCH SỬ AUDIT LOG (1 - *)

Cả 8 bảng `_log` đều tuân thủ mô hình Enterprise Audit Trail:
- `student_pod_log`
- `learning_profile_log`
- `learning_path_log`
- `learning_goal_log`
- `post_log`
- `post_comment_log`
- `assignment_log`
- `assignment_submission_log`

### 4.1. Cấu Trúc Khung Chuẩn (Standard Schema Framework)
| Cột Log | Kiểu dữ liệu | Nullable | Ràng buộc / Mặc định | Ý nghĩa kỹ thuật & nghiệp vụ |
|---|---|:---:|---|---|
| `log_id` | BIGSERIAL | NO | **PRIMARY KEY** | Khóa tự tăng vật lý tối ưu I/O |
| `record_id` | VARCHAR(20) | NO | INDEX B-TREE | Mã ID của thực thể nghiệp vụ bị tác động |
| `action` | VARCHAR(10) | NO | CHECK in ('INSERT', 'UPDATE', 'DELETE') | Hành động DML vừa diễn ra |
| `old_data` | JSONB | YES | INDEX GIN (`gin_trgm_ops` hoặc jsonb_path_ops) | Snapshot toàn bộ bản ghi trước khi thay đổi (Dùng cho UPDATE, DELETE) |
| `new_data` | JSONB | YES | INDEX GIN | Snapshot toàn bộ bản ghi sau khi thay đổi (Dùng cho INSERT, UPDATE) |
| `changed_fields` | JSONB | YES | | Danh sách mảng các trường bị thay đổi (VD: `["progress_percent", "goal_status"]`) |
| `changed_by` | VARCHAR(50) | NO | DEFAULT CURRENT_USER | User DB / Ứng dụng thực hiện thay đổi |
| `logged_at` | TIMESTAMP WITH TIME ZONE | NO | DEFAULT CURRENT_TIMESTAMP, INDEX BRIN/B-TREE | Dấu mốc thời gian chính xác của giao dịch kiểm toán |

Đồng thời, mỗi bảng log còn lưu trữ các cột nghiệp vụ chính ở dạng Flat Columns (như `title`, `progress_percent`, `score`...) để hỗ trợ các câu lệnh SELECT phân tích nhanh mà không cần ép kiểu JSONB trong các truy vấn báo cáo thường quy.
