// ==============================================================================
// FILE: powerbi/02_power_query_m_code.m
// MỤC TIÊU: Bộ mã nguồn ETL Power Query M-Code chuẩn hóa toàn bộ luồng dữ liệu
// CÁC TASK BAO PHỦ:
//   DA-BTT-08: Import dữ liệu & cấu hình query
//   DA-BTT-09: Chuẩn hóa kiểu dữ liệu
//   DA-BTT-10: Xử lý null và duplicate
//   DA-BTT-11: Chuẩn hóa text và trạng thái
//   DA-BTT-12: Merge và append dữ liệu
//   DA-BTT-13: Chuyển đổi JSON thành bảng phẳng
//   DA-BTT-14: Tạo parameter nguồn dữ liệu (Data Folder Parameter)
// SINH VIÊN: Bùi Tấn Thông (2001210999) - Lớp 14DHTH09
// ==============================================================================

// ------------------------------------------------------------------------------
// 1. PARAMETER NGUỒN DỮ LIỆU (DA-BTT-14)
// Giúp chuyển đổi giữa môi trường Test / Staging / Production mà không sửa code query
// ------------------------------------------------------------------------------
let
    pDataFolder = "D:\ThucTap\project\data\" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]
in
    pDataFolder


// ------------------------------------------------------------------------------
// 2. QUERY NẠP & CHUẨN HÓA MIDDLEWARE_SYNC_RUNS (DA-BTT-08 -> DA-BTT-11)
// ------------------------------------------------------------------------------
let
    // 2.1. Đọc file CSV thông qua parameter
    SourcePath = pDataFolder & "Private_DATA\training_data_middleware\middleware_sync_runs.csv",
    Source = Csv.Document(File.Contents(SourcePath), [Delimiter=",", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    // 2.2. Chuẩn hóa kiểu dữ liệu nghiêm ngặt (DA-BTT-09)
    TypedTable = Table.TransformColumnTypes(PromotedHeaders, {
        {"run_key", type text},
        {"correlation_key", type text},
        {"source_system", type text},
        {"object_code", type text},
        {"source_record_key", type text},
        {"status", type text},
        {"master_code", type text},
        {"started_at", type datetimezone},
        {"ended_at", type datetimezone},
        {"created_at", type datetimezone},
        {"duration_seconds", type number},
        {"has_error", type logical}
    }),
    
    // 2.3. Chuẩn hóa text và trạng thái (Trim, Clean, Uppercase) (DA-BTT-11)
    CleanedText = Table.TransformColumns(TypedTable, {
        {"source_system", Text.Upper, type text},
        {"source_system", Text.Trim, type text},
        {"object_code", Text.Upper, type text},
        {"object_code", Text.Trim, type text},
        {"status", Text.Upper, type text},
        {"status", Text.Trim, type text}
    }),
    
    // 2.4. Xử lý Null & Blank (DA-BTT-10)
    // Giữ nguyên master_code null nhưng thay thế hiển thị trong logic UI
    ReplacedNullMaster = Table.ReplaceValue(CleanedText, null, "CHUA_CAP_MA", Replacer.ReplaceValue, {"master_code"}),
    
    // 2.5. Lọc bỏ trùng lặp khóa chính (DA-BTT-10)
    DistinctRows = Table.Distinct(ReplacedNullMaster, {"run_key"})
in
    DistinctRows


// ------------------------------------------------------------------------------
// 3. QUERY EXPAND JSON DỮ LIỆU TỪ API RESPONSE (DA-BTT-13)
// ------------------------------------------------------------------------------
let
    // Giả định response JSON từ Swagger GET /api/control-tower/sync-runs
    JsonText = "{""status"": ""SUCCESS"", ""data"": [{""run_id"": ""run_01"", ""source"": ""ETS"", ""duration"": 0.45}, {""run_id"": ""run_02"", ""source"": ""EOS"", ""duration"": 0.38}]}",
    ParsedJson = Json.Document(JsonText),
    DataList = ParsedJson[data],
    TableFromList = Table.FromList(DataList, Splitter.SplitByNothing(), null, null, ExtraValues.Error),
    ExpandedFields = Table.ExpandRecordColumn(TableFromList, "Column1", {"run_id", "source", "duration"}, {"run_id", "source", "duration"}),
    TypedJsonTable = Table.TransformColumnTypes(ExpandedFields, {
        {"run_id", type text},
        {"source", type text},
        {"duration", type number}
    })
in
    TypedJsonTable


// ------------------------------------------------------------------------------
// 4. QUERY MERGE VÀ APPEND DỮ LIỆU (DA-BTT-12)
// Kết hợp Run với Steps và kiểm tra unmatched
// ------------------------------------------------------------------------------
let
    SourceRuns = DistinctRows,
    StepSource = Csv.Document(File.Contents(pDataFolder & "Private_DATA\training_data_middleware\middleware_sync_steps.csv"), [Delimiter=",", Columns=8, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromotedStepHeaders = Table.PromoteHeaders(StepSource, [PromoteAllScalars=true]),
    
    // Merge (Left Outer Join)
    MergedSteps = Table.NestedJoin(SourceRuns, {"run_key"}, PromotedStepHeaders, {"run_key"}, "StepsDetails", JoinKind.LeftOuter),
    
    // Đếm số lượng bước thực thi cho mỗi run để tránh nhân bản dòng (Row Cartesian Multiplication)
    AddedStepCount = Table.AddColumn(MergedSteps, "StepCount", each Table.RowCount([StepsDetails]), Int64.Type),
    RemovedStepDetails = Table.RemoveColumns(AddedStepCount, {"StepsDetails"})
in
    RemovedStepDetails
