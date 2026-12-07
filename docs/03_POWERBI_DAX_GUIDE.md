# KHỐI 6: MÔ HÌNH DỮ LIỆU BI STAR SCHEMA & BỘ CÔNG THỨC DAX CHUYÊN SÂU
## TÍCH HỢP POWER BI & DASHBOARD ANALYTICS CHO NỀN TẢNG POD LEARNING

---

## 1. MÔ HÌNH DỮ LIỆU ĐA CHIỀU STAR SCHEMA (DATA WAREHOUSE MODEL)

Để tối ưu hóa hiệu năng truy vấn trong Power BI và hỗ trợ tính toán phức tạp, dữ liệu từ PostgreSQL được chuẩn hóa thành mô hình **Star Schema**:

```
                       +----------------------+
                       |       Dim_Date       |
                       +----------------------+
                       | * DateKey            |
                       |   FullDate           |
                       |   Year, Quarter      |
                       |   Month, MonthName   |
                       |   WeekOfYear         |
                       +----------------------+
                                   |
                                   | 1:N
        +--------------------------+--------------------------+
        |                          |                          |
        v                          v                          v
+-------------------+      +-------------------+      +----------------------+
| Fact_GoalProgress |      | Fact_Submissions  |      | Fact_CommunityAct.   |
+-------------------+      +-------------------+      +----------------------+
| * GoalKey         |      | * SubmissionKey   |      | * ActivityKey        |
| # StudentKey (FK) |      | # StudentKey (FK) |      | # StudentKey (FK)    |
| # PodKey (FK)     |      | # AssignmentKey   |      | # PodKey (FK)        |
| # DateKey (FK)    |      | # DateKey (FK)    |      | # DateKey (FK)       |
|   ProgressPercent |      |   Score           |      |   PostCount          |
|   TargetScore     |      |   MaxScore        |      |   CommentCount       |
|   IsCompleted     |      |   WeightPercent   |      |   UpvoteCount        |
|   GoalStatus      |      |   SubmissionStatus|      |   EngagementScore    |
+-------------------+      +-------------------+      +----------------------+
        |                          |                          |
        +-----------------+        |        +-----------------+
                          |        |        |
                         N:1      N:1      N:1
                          |        |        |
                          v        v        v
                   +----------------------------------+
                   |           Dim_Student            |
                   +----------------------------------+
                   | * StudentKey (LP_YYMM_SEQ6)      |
                   |   StudentCode                    |
                   |   FullName                       |
                   |   Email, Phone                   |
                   |   CurrentLevel                   |
                   |   TargetField                    |
                   |   TotalStudyHours                |
                   |   ProfileStatus                  |
                   +----------------------------------+
                                   |
                                  N:1
                                   |
                                   v
                   +----------------------------------+
                   |             Dim_Pod              |
                   +----------------------------------+
                   | * PodKey (POD_YYMM_SEQ6)         |
                   |   PodName                        |
                   |   MentorId                       |
                   |   MaxMembers                     |
                   |   PodStatus                      |
                   +----------------------------------+
```

---

## 2. KẾT NỐI POSTGRESQL & POWER QUERY M SCRIPT

### 2.1. Cấu Hình Kết Nối DirectQuery / Import
- **Server:** `localhost:5433` (hoặc `localhost:5432` tùy môi trường cài đặt)
- **Database:** `edtech_learning_db`
- **Khuyến nghị:** Sử dụng chế độ **Import Mode** cho Dimension và chế độ **Dual / DirectQuery** nếu dữ liệu cần cập nhật thời gian thực.
- Nạp trực tiếp các Views từ Khối 5 (`vw_student_learning_progress_summary`, `vw_community_engagement_mart`, `mv_pod_performance_summary`).

### 2.2. Power Query M Code: Tự Động Tạo Bảng `Dim_Date`
Mở Power Query Editor -> `New Source` -> `Blank Query` -> dán đoạn mã sau:

```powerquery
let
    StartDate = #date(2026, 1, 1),
    EndDate = #date(2026, 12, 31),
    DayCount = Duration.Days(Duration.From(EndDate - StartDate)) + 1,
    DateList = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),
    TableFromList = Table.FromList(DateList, Splitter.SplitByNothing(), {"FullDate"}, null, ExtraValues.Error),
    ChangedType = Table.TransformColumnTypes(TableFromList,{{"FullDate", type date}}),
    InsertDateKey = Table.AddColumn(ChangedType, "DateKey", each Date.ToText([FullDate], "yyyyMMdd"), type text),
    InsertYear = Table.AddColumn(InsertDateKey, "Year", each Date.Year([FullDate]), Int64.Type),
    InsertQuarter = Table.AddColumn(InsertYear, "Quarter", each "Q" & Text.From(Date.QuarterOfYear([FullDate])), type text),
    InsertMonth = Table.AddColumn(InsertQuarter, "MonthNumber", each Date.Month([FullDate]), Int64.Type),
    InsertMonthName = Table.AddColumn(InsertMonth, "MonthName", each Date.ToText([FullDate], "MMMM", "vi-VN"), type text),
    InsertMonthYear = Table.AddColumn(InsertMonthName, "MonthYear", each Date.ToText([FullDate], "yyyy-MM"), type text),
    InsertWeek = Table.AddColumn(InsertMonthYear, "WeekOfYear", each Date.WeekOfYear([FullDate]), Int64.Type),
    InsertDayOfWeek = Table.AddColumn(InsertWeek, "DayOfWeek", each Date.DayOfWeekName([FullDate], "vi-VN"), type text),
    InsertIsWeekend = Table.AddColumn(InsertDayOfWeek, "IsWeekend", each if Date.DayOfWeek([FullDate], Day.Monday) >= 5 then 1 else 0, Int64.Type)
in
    InsertIsWeekend
```

---

## 3. BỘ HƠN 25 CÔNG THỨC DAX CHUYÊN SÂU ĐO LƯỜNG HIỆU SUẤT

Tạo một bảng tính toán chuyên dụng `_Measures` trong Power BI để lưu trữ toàn bộ các chỉ số dưới đây:

### NHÓM 1: CÁC CHỈ SỐ CỐT LÕI (CORE LEARNING PERFORMANCE)

#### 1. Tổng số học viên
```dax
[Total Students] = 
DISTINCTCOUNT(Dim_Student[StudentKey])
```

#### 2. Số học viên đang hoạt động
```dax
[Active Students] = 
CALCULATE(
    [Total Students],
    Dim_Student[ProfileStatus] = "active"
)
```

#### 3. Tổng số mục tiêu học tập
```dax
[Total Goals] = 
COUNTROWS(Fact_GoalProgress)
```

#### 4. Số mục tiêu đã hoàn thành
```dax
[Completed Goals] = 
CALCULATE(
    [Total Goals],
    Fact_GoalProgress[GoalStatus] = "completed" || Fact_GoalProgress[ProgressPercent] >= 100.00
)
```

#### 5. Tỷ lệ hoàn thành mục tiêu (%)
```dax
[Goal Completion Rate %] = 
DIVIDE(
    [Completed Goals],
    [Total Goals],
    0
)
```

#### 6. Điểm trung bình bài tập toàn hệ thống
```dax
[Average Submission Score] = 
AVERAGE(Fact_Submissions[Score])
```

#### 7. Tỷ lệ nộp bài đúng hạn (%)
```dax
[On-Time Submission Rate %] = 
DIVIDE(
    CALCULATE(
        COUNTROWS(Fact_Submissions),
        Fact_Submissions[SubmittedAt] <= RELATED(Dim_Assignment[DueDate])
    ),
    COUNTROWS(Fact_Submissions),
    0
)
```

#### 8. Tổng số giờ học tích lũy
```dax
[Total Study Hours Accumulated] = 
SUM(Dim_Student[TotalStudyHours])
```

---

### NHÓM 2: CHỈ SỐ TƯƠNG TÁC MẠNG XÃ HỘI HỌC TẬP (COMMUNITY ENGAGEMENT)

#### 9. Tổng số bài thảo luận
```dax
[Total Posts] = 
COUNTROWS(Fact_CommunityActivity)
```

#### 10. Tổng số bình luận học tập
```dax
[Total Comments] = 
SUM(Fact_CommunityActivity[CommentCount])
```

#### 11. Tổng số lượt tán thành (Upvotes)
```dax
[Total Upvotes] = 
SUM(Fact_CommunityActivity[UpvoteCount])
```

#### 12. Điểm tương tác cộng đồng tổng hợp (Community Engagement Index)
*Trọng số chuẩn hóa: 3 điểm/Post + 2 điểm/Comment + 1 điểm/Upvote*
```dax
[Community Engagement Score] = 
([Total Posts] * 3) + ([Total Comments] * 2) + [Total Upvotes]
```

#### 13. Tỷ lệ thảo luận trung bình trên mỗi bài viết
```dax
[Comments Per Post Ratio] = 
DIVIDE([Total Comments], [Total Posts], 0)
```

#### 14. Tỷ lệ học viên tích cực tương tác (%)
```dax
[Active Contributors %] = 
DIVIDE(
    DISTINCTCOUNT(Fact_CommunityActivity[StudentKey]),
    [Active Students],
    0
)
```

---

### NHÓM 3: CHỈ SỐ CHUỖI THỜI GIAN & TĂNG TRƯỞNG (TIME INTELLIGENCE)

#### 15. Lũy kế mục tiêu hoàn thành từ đầu năm (YTD)
```dax
[Goals Completed YTD] = 
TOTALYTD([Completed Goals], Dim_Date[FullDate])
```

#### 16. Số bài nộp trong tháng hiện tại (MTD)
```dax
[Submissions MTD] = 
TOTALMTD(COUNTROWS(Fact_Submissions), Dim_Date[FullDate])
```

#### 17. Số mục tiêu hoàn thành của tháng trước (Prior Month)
```dax
[Prior Month Completed Goals] = 
CALCULATE(
    [Completed Goals],
    PREVIOUSMONTH(Dim_Date[FullDate])
)
```

#### 18. Tỷ lệ tăng trưởng hoàn thành mục tiêu tháng theo tháng (MoM Growth %)
```dax
[MoM Goal Completion Growth %] = 
DIVIDE(
    [Completed Goals] - [Prior Month Completed Goals],
    [Prior Month Completed Goals],
    0
)
```

#### 19. Tỷ lệ tăng trưởng số bài nộp so với cùng kỳ năm trước (YoY %)
```dax
[YoY Submissions Growth %] = 
VAR CurrentSubs = COUNTROWS(Fact_Submissions)
VAR PriorSubs = CALCULATE(COUNTROWS(Fact_Submissions), SAMEPERIODLASTYEAR(Dim_Date[FullDate]))
RETURN
    DIVIDE(CurrentSubs - PriorSubs, PriorSubs, 0)
```

#### 19b. Tốc độ tăng trưởng bài nộp theo tuần (WoW Submissions Growth %)
```dax
[WoW Submissions Growth %] = 
VAR CurrentWeekSubs = COUNTROWS(Fact_Submissions)
VAR PriorWeekSubs = 
    CALCULATE(
        COUNTROWS(Fact_Submissions),
        DATEADD(Dim_Date[FullDate], -7, DAY)
    )
RETURN
    DIVIDE(CurrentWeekSubs - PriorWeekSubs, PriorWeekSubs, 0)
```

#### 19c. Tỷ lệ hoàn thành mục tiêu đúng hạn (On-Time Goal Completion Rate %)
```dax
[On-Time Goal Completion Rate %] = 
DIVIDE(
    CALCULATE(
        COUNTROWS(Fact_GoalProgress),
        Fact_GoalProgress[GoalStatus] = "completed",
        Fact_GoalProgress[ProgressPercent] >= 100.0
    ),
    CALCULATE(
        COUNTROWS(Fact_GoalProgress),
        Fact_GoalProgress[GoalStatus] IN {"completed", "overdue"}
    ),
    0
)
```

#### 19d. Chỉ số gắn kết cộng đồng nâng cao (Engagement Index with Role-playing Dimensions)
```dax
[Engagement Index] = 
VAR PostPoints = CALCULATE([Total Posts] * 10, USERELATIONSHIP(Fact_CommunityActivity[DateKey], Dim_Date[DateKey]))
VAR CommentPoints = CALCULATE([Total Comments] * 5, USERELATIONSHIP(Fact_CommunityActivity[DateKey], Dim_Date[DateKey]))
VAR UpvotePoints = CALCULATE([Total Upvotes] * 2, USERELATIONSHIP(Fact_CommunityActivity[DateKey], Dim_Date[DateKey]))
RETURN
    DIVIDE(PostPoints + CommentPoints + UpvotePoints, [Active Students], 0)
```

---

### NHÓM 4: XẾP HẠNG, PHÂN TẦNG VÀ CẢNH BÁO RỦI RO (RANKING & SEGMENTATION)

#### 20. Xếp hạng học viên toàn hệ thống
```dax
[Student Overall Rank] = 
IF(
    ISBLANK([Average Submission Score]),
    BLANK(),
    RANKX(ALL(Dim_Student), [Average Submission Score], , DESC, Dense)
)
```

#### 21. Xếp hạng học viên trong nội bộ nhóm Pod
```dax
[Student Rank in Pod] = 
IF(
    ISBLANK([Average Submission Score]),
    BLANK(),
    RANKX(
        ALLEXCEPT(Dim_Student, Dim_Pod[PodKey]),
        [Average Submission Score],
        ,
        DESC,
        Dense
    )
)
```

#### 22. Top 10 học viên có điểm cao nhất
```dax
[Top 10 Students Flag] = 
IF([Student Overall Rank] <= 10 && NOT(ISBLANK([Student Overall Rank])), 1, 0)
```

#### 23. Số lượng học viên nguy cơ tụt hậu (At-Risk Students)
*Tiêu chí At-Risk: Điểm trung bình < 65 hoặc Tỷ lệ hoàn thành mục tiêu < 40%*
```dax
[At-Risk Students Count] = 
CALCULATE(
    [Total Students],
    FILTER(
        Dim_Student,
        [Average Submission Score] < 65.00 || [Goal Completion Rate %] < 0.40
    )
)
```

#### 24. Điểm tương tác trung bình của nhóm Pod
```dax
[Pod Average Engagement] = 
AVERAGEX(
    VALUES(Dim_Pod[PodKey]),
    [Community Engagement Score]
)
```

---

### NHÓM 5: PHÂN TÍCH KIỂM TOÁN LỊCH SỬ & TỐC ĐỘ HỌC TẬP (AUDIT & VELOCITY)

#### 25. Tổng số sự kiện kiểm toán được ghi vết
```dax
[Total Audit Events] = 
COUNTROWS(Fact_AuditLogs)
```

#### 26. Vận tốc bứt phá tiến độ trung bình (Daily Progress Velocity)
```dax
[Avg Progress Velocity (Day)] = 
AVERAGEX(
    FILTER(Fact_AuditLogs, Fact_AuditLogs[DaysSinceLastUpdate] > 0),
    DIVIDE(Fact_AuditLogs[ProgressIncrement], Fact_AuditLogs[DaysSinceLastUpdate], 0)
)
```

#### 27. Đánh giá phân loại năng lực động (Dynamic Academic Tier)
```dax
[Dynamic Academic Tier] = 
SWITCH(
    TRUE(),
    [Average Submission Score] >= 90.00 && [Goal Completion Rate %] >= 0.80, "Xuất sắc (Elite)",
    [Average Submission Score] >= 80.00, "Giỏi (Proficient)",
    [Average Submission Score] >= 65.00, "Khá (Competent)",
    "Cần hỗ trợ (At-Risk)"
)
```

---

## 4. Thiết kế Bố cục Giao diện 4 Trang Dashboard Power BI

### Trang 1: Tổng quan Hiệu suất Học tập (Executive Overview)
Mục tiêu: Cung cấp góc nhìn tổng hợp cho Ban Quản trị và Quản lý Đào tạo về tình hình học tập toàn hệ thống.

| Vị trí | Tên Visual | Loại biểu đồ | Chỉ số / Trường dữ liệu |
|---|---|---|---|
| Hàng đầu | Thẻ KPI Cards | Multi-row Card | `[Total Students]`, `[Goal Completion Rate %]`, `[Average Submission Score]`, `[Community Engagement Score]` |
| Trái - Giữa | Hiệu suất theo Pod | Clustered Bar Chart | Trục Y: `Dim_Pod[PodName]`, Trục X: `[Average Submission Score]` (sắp xếp giảm dần) |
| Phải - Giữa | Xu hướng hoàn thành mục tiêu | Line Chart | Trục X: `Dim_Date[MonthYear]`, Trục Y: `[Completed Goals]`, Tooltip: `[MoM Goal Completion Growth %]` |
| Trái - Dưới | Phân bố trình độ học viên | Donut Chart | Legend: `Dim_Student[CurrentLevel]`, Values: `[Total Students]` |
| Phải - Dưới | Tổng hợp theo chuyên ngành | Matrix Grid | Rows: `Dim_Student[TargetField]`, Values: Sĩ số, Điểm TB, Tỷ lệ hoàn thành % |

### Trang 2: Theo dõi Tiến độ và Mục tiêu Cá nhân (Student Goal Tracking)
Mục tiêu: Giúp học viên và Cố vấn học tập (Mentor) theo dõi chi tiết lộ trình học tập từng cá nhân.

| Vị trí | Tên Visual | Loại biểu đồ | Chỉ số / Trường dữ liệu |
|---|---|---|---|
| Đỉnh | Bộ lọc Slicers | Dropdown Slicers | `Dim_Pod[PodName]`, `Dim_Student[FullName]`, `Fact_GoalProgress[GoalStatus]` |
| Trái - Trên | Hồ sơ sinh viên | Card Profile | `FullName`, `StudentCode`, `TargetField`, `TotalStudyHours`, `[Student Rank in Pod]` |
| Trái - Giữa | Thước đo tiến độ | Radial Gauge | Value: `[Goal Completion Rate %]`, Target: 1.0 (100%), Min: 0, Max: 1 |
| Phải - Giữa | Tương quan giờ học và điểm | Scatter Plot | Trục X: `TotalStudyHours`, Trục Y: `[Average Submission Score]`, Details: `StudentKey` |
| Hàng dưới | Danh sách mục tiêu chi tiết | Table with Data Bars | `SubjectCode`, `Title`, `TargetDate`, `ProgressPercent` (Data Bar), `GoalStatus` |

### Trang 3: Mạng Xã hội Học tập và Tương tác Pod (Community Hub)
Mục tiêu: Đánh giá mức độ tích cực tham gia thảo luận và chia sẻ kiến thức của từng nhóm học tập.

| Vị trí | Tên Visual | Loại biểu đồ | Chỉ số / Trường dữ liệu |
|---|---|---|---|
| Hàng đầu | Thẻ thống kê tương tác | Card Visuals | `[Total Posts]`, `[Total Comments]`, `[Comments Per Post Ratio]`, `[Active Contributors %]` |
| Trái | Bản đồ tương tác theo Pod | Treemap | Group: `Dim_Pod[PodName]`, Values: `[Community Engagement Score]` |
| Phải - Trên | Phân loại thể loại bài đăng | Stacked Column Chart | Trục X: `Fact_Posts[PostType]`, Trục Y: Số lượng bài viết, Legend: `Visibility` |
| Phải - Dưới | Top bài viết thảo luận sôi nổi | Table Grid | `PostTitle`, `AuthorName`, `CommentCount`, `UpvoteCount`, `ThreadDepth` |

### Trang 4: Kiểm toán Tiến độ và Đánh giá Bài tập (Audit Trail & Grading)
Mục tiêu: Hỗ trợ giảng viên kiểm toán lịch sử thay đổi tiến độ học tập và giám sát phân bố điểm thi.

| Vị trí | Tên Visual | Loại biểu đồ | Chỉ số / Trường dữ liệu |
|---|---|---|---|
| Hàng đầu | Thẻ giám sát bài nộp | Card Visuals | Tổng bài nộp, Tỷ lệ đã chấm %, `[On-Time Submission Rate %]`, `[At-Risk Students Count]` |
| Trái | Phổ điểm bài tập | Histogram Column | Trục X: Dải điểm (Bin 10 điểm), Trục Y: Số lượng bài nộp |
| Phải - Trên | Mật độ cập nhật dữ liệu | Area Chart | Trục X: Giờ trong ngày (0-23h), Trục Y: Số sự kiện `[Total Audit Events]` |
| Hàng dưới | Lịch sử kiểm toán JSONB | Matrix Log Table | `LoggedAt`, `GoalKey`, `StudentName`, `StartingProgress` -> `EndingProgress`, `Vận tốc/ngày`, `ChangedBy` |

---

## 5. Hướng dẫn Trình diễn Power BI Khi Báo cáo

1. **Trình bày Mô hình Star Schema:** Giải thích cấu trúc Fact & Dimension, mối quan hệ 1-N chiều đơn và vai trò của bảng Ngày (`Dim_Date`).
2. **Demo Tương tác Cross-Filtering:** Chọn một Pod cụ thể trên biểu đồ Bar Chart tại Trang 1 để toàn bộ các visual khác tự động lọc dữ liệu tương ứng.
3. **Demo Kiểm tra Cá nhân hóa:** Tại Trang 2, tìm kiếm hồ sơ học viên để xem bảng Matrix danh sách mục tiêu và thanh tiến độ Data Bar.
4. **Demo Bóc tách Audit Log:** Tại Trang 4, trình bày cơ chế trích xuất dữ liệu JSONB từ CSDL và công thức tính vận tốc tăng trưởng tiến độ (`Learning Velocity`).
