# BỘ TỪ ĐIỂN CÔNG THỨC DAX CHUYÊN SÂU (DAX MEASURES CATALOG)
**Dự án:** Hệ thống Giám sát Vận hành Đồng bộ Dữ liệu và Cảnh báo (Middleware Control Tower)  
**Phân hệ:** Vận hành đồng bộ và cảnh báo  
**Sinh viên thực hiện:** Bùi Tấn Thông (MSSV: 2001210999) - Lớp 14DHTH09  
**Nhiệm vụ:** DA-BTT-31 (8 Measure cơ bản), DA-BTT-32 (4 Time Intelligence), DA-BTT-33 (4 Ranking & Variance)

---

## I. 8 CÔNG THỨC DAX CƠ BẢN (EXPLICIT BASIC MEASURES - DA-BTT-31)

### 1. Tổng số lượt đồng bộ (Total Sync Runs)
```dax
Total Sync Runs = COUNTROWS(Fact_SyncRuns)
```
*Diễn giải:* Đếm tổng số bản ghi trong bảng Fact_SyncRuns theo filter context hiện hành.

### 2. Số lượt đồng bộ thành công (Success Runs)
```dax
Success Runs = 
CALCULATE(
    COUNTROWS(Fact_SyncRuns),
    Fact_SyncRuns[status] = "SUCCESS"
)
```

### 3. Số lượt đồng bộ thất bại (Failed Runs)
```dax
Failed Runs = 
CALCULATE(
    COUNTROWS(Fact_SyncRuns),
    Fact_SyncRuns[status] = "FAILED" || Fact_SyncRuns[has_error] = TRUE()
)
```

### 4. Tỷ lệ thành công (Success Rate %)
```dax
Success Rate Pct = 
DIVIDE(
    [Success Runs],
    [Total Sync Runs],
    0
) * 100
```
*Kỹ thuật:* Sử dụng hàm `DIVIDE()` xử lý triệt để lỗi chia cho 0 (`#DIV/0!`), trả về 0 khi không có lượt chạy.

### 5. Tỷ lệ thất bại (Failure Rate %)
```dax
Failure Rate Pct = 
DIVIDE(
    [Failed Runs],
    [Total Sync Runs],
    0
) * 100
```

### 6. Số lượng giao dịch duy nhất (Distinct Correlations)
```dax
Distinct Correlations = DISTINCTCOUNT(Fact_SyncRuns[correlation_key])
```

### 7. Thời gian thực thi trung bình (Avg Duration Seconds)
```dax
Avg Duration Sec = AVERAGE(Fact_SyncRuns[duration_seconds])
```

### 8. Thông lượng xử lý hệ thống (Throughput Records/Sec)
```dax
Throughput Rec Per Sec = 
VAR TotalDuration = SUM(Fact_SyncRuns[duration_seconds])
VAR TotalRecords = [Total Sync Runs]
RETURN
    DIVIDE(TotalRecords, TotalDuration, 0)
```

---

## II. 4 CÔNG THỨC THỜI GIAN (TIME INTELLIGENCE MEASURES - DA-BTT-32)

### 9. Lượt đồng bộ lũy kế trong tháng (MTD Sync Runs)
```dax
MTD Sync Runs = 
TOTALMTD(
    [Total Sync Runs],
    Dim_Date[full_date]
)
```

### 10. Lượt đồng bộ kỳ trước (Previous Month Runs - MoM Base)
```dax
PM Sync Runs = 
CALCULATE(
    [Total Sync Runs],
    PREVIOUSMONTH(Dim_Date[full_date])
)
```

### 11. Tốc độ tăng trưởng so với tháng trước (MoM Growth %)
```dax
MoM Growth Pct = 
VAR CurrentRuns = [Total Sync Runs]
VAR PrevRuns = [PM Sync Runs]
RETURN
    DIVIDE(CurrentRuns - PrevRuns, PrevRuns, 0) * 100
```

### 12. Trung bình động thời gian xử lý 7 ngày (Rolling 7-Day Avg Duration)
```dax
Rolling 7D Avg Duration = 
AVERAGEX(
    DATESINPERIOD(
        Dim_Date[full_date],
        LASTDATE(Dim_Date[full_date]),
        -7,
        DAY
    ),
    [Avg Duration Sec]
)
```

---

## III. 4 CÔNG THỨC XẾP HẠNG VÀ ĐỘ LỆCH (RANKING & VARIANCE MEASURES - DA-BTT-33)

### 13. Xếp hạng đối tượng theo thời gian thực thi (Rank Objects by Duration)
```dax
Rank Object By Duration = 
RANKX(
    ALL(Dim_Object[object_code]),
    [Avg Duration Sec],
    ,
    DESC,
    Dense
)
```

### 14. Độ lệch so với mục tiêu SLA (Duration Variance vs SLA)
```dax
-- SLA cam kết thời gian xử lý <= 1.0 giây
Duration Variance vs SLA = 
VAR SLA_Target = 1.0
RETURN
    [Avg Duration Sec] - SLA_Target
```

### 15. Tỷ lệ % chênh lệch so với SLA (% Variance vs SLA)
```dax
Pct Variance vs SLA = 
VAR SLA_Target = 1.0
RETURN
    DIVIDE([Avg Duration Sec] - SLA_Target, SLA_Target, 0) * 100
```

### 16. Tổng số bản ghi lệch đối soát (Total Discrepancies)
```dax
Total Discrepancies = COUNTROWS(Fact_Reconciliation)
```
