"""
Script tạo file Excel Từ Điển Chỉ Số KPI (KPI Dictionary) chuyên nghiệp
Cho dự án Middleware Control Tower - Sinh viên Bùi Tấn Thông (14DHTH09)
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def create_kpi_workbook(filepath):
    wb = openpyxl.Workbook()
    
    # -------------------------------------------------------------
    # STYLES & PALETTE (Corporate Navy & Soft Accents)
    # -------------------------------------------------------------
    font_main_title = Font(name="Calibri", size=15, bold=True, color="FFFFFF")
    font_sub_title = Font(name="Calibri", size=10, italic=True, color="FFFFFF")
    font_section = Font(name="Calibri", size=11, bold=True, color="1F4E79")
    font_tbl_header = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    font_cell = Font(name="Calibri", size=10, color="000000")
    font_cell_bold = Font(name="Calibri", size=10, bold=True, color="000000")
    font_code = Font(name="Consolas", size=9.5, color="1A252C")
    
    fill_banner = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    fill_header = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
    fill_sub_header = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    fill_zebra = PatternFill(start_color="F2F5F9", end_color="F2F5F9", fill_type="solid")
    fill_white = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
    
    # Status badges
    fill_pass = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
    font_pass = Font(name="Calibri", size=10, bold=True, color="375623")
    fill_highlight = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
    font_highlight = Font(name="Calibri", size=10, bold=True, color="7F6000")

    border_thin = Side(border_style="thin", color="D9D9D9")
    border_thick_bottom = Side(border_style="medium", color="2F5597")
    cell_border = Border(left=border_thin, right=border_thin, top=border_thin, bottom=border_thin)
    header_border = Border(left=border_thin, right=border_thin, top=border_thin, bottom=border_thick_bottom)

    align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_left = Alignment(horizontal="left", vertical="center", wrap_text=True)
    align_right = Alignment(horizontal="right", vertical="center", wrap_text=True)

    # =============================================================
    # SHEET 1: KPI DICTIONARY
    # =============================================================
    ws1 = wb.active
    ws1.title = "Từ Điển KPI"
    ws1.views.sheetView[0].showGridLines = True

    # Banner
    ws1.merge_cells("A1:L1")
    ws1["A1"] = "CÔNG TY CỔ PHẦN GIẢI PHÁP CÔNG NGHỆ GIÁO DỤC ETECHS — PHÒNG KỸ THUẬT DỮ LIỆU & AI"
    ws1["A1"].font = font_sub_title
    ws1["A1"].fill = fill_banner
    ws1["A1"].alignment = align_center
    ws1.row_dimensions[1].height = 24

    ws1.merge_cells("A2:L2")
    ws1["A2"] = "BẢNG TỪ ĐIỂN CHỈ SỐ KPI VẬN HÀNH ĐỒNG BỘ DỮ LIỆU (MIDDLEWARE CONTROL TOWER)"
    ws1["A2"].font = font_main_title
    ws1["A2"].fill = fill_banner
    ws1["A2"].alignment = align_center
    ws1.row_dimensions[2].height = 28

    ws1.merge_cells("A3:L3")
    ws1["A3"] = "Sinh viên thực hiện: BÙI TẤN THÔNG  |  MSSV: 2001210999  |  Lớp: 14DHTH09  |  Nhiệm vụ: DA-BTT-03 (Tuần 1)"
    ws1["A3"].font = font_sub_title
    ws1["A3"].fill = fill_banner
    ws1["A3"].alignment = align_center
    ws1.row_dimensions[3].height = 22

    ws1.row_dimensions[4].height = 10 # Blank spacer

    # Table Header Row 5
    headers_ws1 = [
        ("STT", 6),
        ("Tên Chỉ Số KPI", 26),
        ("Tên Tiếng Anh", 22),
        ("Mã KPI", 10),
        ("Đơn Vị", 12),
        ("Mức Hạt (Grain)", 18),
        ("Công Thức Toán Học / Nghiệp Vụ", 32),
        ("Biểu Thức Đo Lường DAX (Power BI)", 36),
        ("Xử Lý Mẫu = 0 / NULL", 24),
        ("Ngưỡng Cam Kết SLA", 18),
        ("Thực Tế (90 Ngày)", 18),
        ("Đánh Giá SLA", 16)
    ]

    for col_idx, (header_text, width) in enumerate(headers_ws1, start=1):
        cell = ws1.cell(row=5, column=col_idx, value=header_text)
        cell.font = font_tbl_header
        cell.fill = fill_header
        cell.alignment = align_center
        cell.border = header_border
        col_letter = get_column_letter(col_idx)
        ws1.column_dimensions[col_letter].width = width

    ws1.row_dimensions[5].height = 32

    # Data Rows
    kpi_data = [
        (
            1,
            "Tỷ lệ đồng bộ thành công",
            "Success Rate",
            "KPI_SR",
            "Phần trăm (%)",
            "1 Lượt chạy (Run)",
            "(Số lượt SUCCESS / Tổng số lượt) * 100",
            "DIVIDE(CALCULATE(COUNTROWS('Fact_SyncRuns'), 'Fact_SyncRuns'[status] = \"SUCCESS\"), COUNTROWS('Fact_SyncRuns'), 1.0) * 100",
            "Trả về 100.0% nếu tổng số lượt chạy = 0. Sử dụng DIVIDE() an toàn.",
            ">= 99.50%",
            "99.91%",
            "ĐẠT SLA"
        ),
        (
            2,
            "Tỷ lệ đồng bộ thất bại",
            "Failure Rate",
            "KPI_FR",
            "Phần trăm (%)",
            "1 Lượt chạy (Run)",
            "(Số lượt FAILED hoặc has_error=TRUE / Tổng lượt) * 100",
            "DIVIDE(CALCULATE(COUNTROWS('Fact_SyncRuns'), 'Fact_SyncRuns'[status] = \"FAILED\" || 'Fact_SyncRuns'[has_error] = TRUE()), COUNTROWS('Fact_SyncRuns'), 0.0) * 100",
            "Trả về 0.0% nếu không có lượt chạy. Kích hoạt cảnh báo P1 khi > 0.5%.",
            "<= 0.50%",
            "0.09%",
            "ĐẠT SLA"
        ),
        (
            3,
            "Thông lượng xử lý",
            "Throughput",
            "KPI_TP",
            "Bản ghi / giây",
            "Toàn hệ thống / ngày",
            "Tổng số bản ghi xử lý / Tổng số giây thực thi",
            "DIVIDE(SUM('Fact_SyncRuns'[total_records]), SUM('Fact_SyncRuns'[duration_seconds]), 0)",
            "Nếu tổng thời gian = 0 hoặc rỗng, trả về 0 để tránh lỗi chia.",
            ">= 1.50 rec/s",
            "2.17 rec/s",
            "VƯỢT CHỈ TIÊU"
        ),
        (
            4,
            "Thời gian thực thi trung bình",
            "Average Duration",
            "KPI_DUR",
            "Giây (seconds)",
            "1 Lượt chạy (Run)",
            "Trung bình cộng (ended_at - started_at)",
            "AVERAGE('Fact_SyncRuns'[duration_seconds])",
            "Nếu ended_at bị khuyết thiếu, ghi nhận cảnh báo TIMEOUT / WARNING.",
            "<= 1.00 s",
            "0.46 s",
            "XUẤT SẮC"
        ),
        (
            5,
            "Độ trễ hàng đợi (Độ tươi)",
            "Queue Latency / Freshness",
            "KPI_LAT",
            "Giây (seconds)",
            "1 Bản ghi phát sinh",
            "started_at - created_at (thời gian chờ nạp)",
            "AVERAGE('Fact_SyncRuns'[queue_latency_seconds])",
            "Nếu created_at rỗng, mặc định lấy timestamp nạp vào hệ thống.",
            "<= 5.00 s",
            "1.82 s",
            "ĐẠT SLA"
        ),
        (
            6,
            "Tỷ lệ bước con thành công",
            "Step Success Rate",
            "KPI_SSR",
            "Phần trăm (%)",
            "Cấp bước con (Step)",
            "(Số bước SUCCESS / Tổng số bước con) * 100",
            "DIVIDE(CALCULATE(COUNTROWS('Fact_SyncSteps'), 'Fact_SyncSteps'[step_status] = \"SUCCESS\"), COUNTROWS('Fact_SyncSteps'), 1.0) * 100",
            "Theo dõi chi tiết 3.646 bước con (Fetch, Transform, Store).",
            ">= 99.50%",
            "99.94%",
            "ĐẠT SLA"
        ),
        (
            7,
            "Tỷ lệ lệch dữ liệu đối soát",
            "Reconciliation Drift Rate",
            "KPI_RDR",
            "Phần trăm (%)",
            "Cấp trường đối soát",
            "(Số bản ghi sai khác / Tổng bản ghi đối soát) * 100",
            "DIVIDE(COUNTROWS('Fact_ReconciliationDetails'), SUM('Fact_ReconciliationRuns'[total_records_checked]), 0.0) * 100",
            "Trả về 0.0% nếu khớp hoàn toàn. Phát hiện sai lệch trường liên lạc.",
            "<= 2.00%",
            "1.36%",
            "TRONG NGƯỠNG"
        )
    ]

    for row_idx, row_values in enumerate(kpi_data, start=6):
        ws1.row_dimensions[row_idx].height = 42
        is_zebra = (row_idx % 2 == 1)
        row_fill = fill_zebra if is_zebra else fill_white

        for col_idx, val in enumerate(row_values, start=1):
            cell = ws1.cell(row=row_idx, column=col_idx, value=val)
            cell.border = cell_border
            cell.fill = row_fill

            # Styling specific columns
            if col_idx == 1:
                cell.font = font_cell_bold
                cell.alignment = align_center
            elif col_idx in [2, 3]:
                cell.font = font_cell_bold if col_idx == 2 else font_cell
                cell.alignment = align_left
            elif col_idx in [4, 5, 6]:
                cell.font = font_code if col_idx == 4 else font_cell
                cell.alignment = align_center
            elif col_idx in [7, 8]:
                cell.font = font_code
                cell.alignment = align_left
            elif col_idx == 9:
                cell.font = font_cell
                cell.alignment = align_left
            elif col_idx in [10, 11]:
                cell.font = font_cell_bold
                cell.alignment = align_center
            elif col_idx == 12:
                cell.alignment = align_center
                if "ĐẠT" in str(val) or "XUẤT SẮC" in str(val) or "VƯỢT" in str(val):
                    cell.font = font_pass
                    cell.fill = fill_pass
                else:
                    cell.font = font_highlight
                    cell.fill = fill_highlight

    # Freeze Panes
    ws1.freeze_panes = "C6"

    # =============================================================
    # SHEET 2: CORNER CASES & HANDLING
    # =============================================================
    ws2 = wb.create_sheet(title="Trường Hợp Góc & Ngoại Lệ")
    ws2.views.sheetView[0].showGridLines = True

    # Banner Sheet 2
    ws2.merge_cells("A1:G1")
    ws2["A1"] = "QUY TẮC XỬ LÝ DỮ LIỆU BẤT THƯỜNG & TRƯỜNG HỢP GÓC (CORNER CASES)"
    ws2["A1"].font = font_main_title
    ws2["A1"].fill = fill_banner
    ws2["A1"].alignment = align_center
    ws2.row_dimensions[1].height = 28

    headers_ws2 = [
        ("STT", 6),
        ("Tình Huống Nghiệp Vụ", 25),
        ("Biểu Hiện Nhận Diện Trong Dữ Liệu", 30),
        ("Rủi Ro Kỹ Thuật", 28),
        ("Quy Tắc Chuẩn Hóa & Xử Lý (Data Rule)", 40),
        ("Mã Lỗi / Chỉ Báo", 16),
        ("Kết Quả Kiểm Thử", 18)
    ]

    for col_idx, (header_text, width) in enumerate(headers_ws2, start=1):
        cell = ws2.cell(row=3, column=col_idx, value=header_text)
        cell.font = font_tbl_header
        cell.fill = fill_header
        cell.alignment = align_center
        cell.border = header_border
        col_letter = get_column_letter(col_idx)
        ws2.column_dimensions[col_letter].width = width

    ws2.row_dimensions[3].height = 28

    corner_cases = [
        (
            1,
            "Lượt chạy không kết thúc (Dangling Runs)",
            "Có trường started_at hợp lệ nhưng ended_at mang giá trị NULL.",
            "Làm sai lệch thời gian thực thi (duration) và gây báo động giả.",
            "Gán trạng thái STALLED. Đo lường duration = now - started_at. Nếu vượt ngưỡng 30s thì tự động cưỡng chế chuyển thành FAILED và phát cảnh báo P1.",
            "ERR_DANGLING_01",
            "ĐÃ KIỂM THỬ (PASS)"
        ),
        (
            2,
            "Bất đồng bộ cờ trạng thái Run vs Step",
            "Bảng middleware_sync_steps có bước bị FAILED nhưng bảng cha runs vẫn ghi SUCCESS.",
            "Bỏ sót sự cố hỏng dữ liệu ngầm, đánh giá sai tính toàn vẹn hệ thống.",
            "Áp dụng biểu thức logic bao quát: has_error = TRUE HOẶC status = 'FAILED' để bắt trọn mọi sự cố tại mọi cấp bậc.",
            "WARN_STEP_MISMATCH",
            "ĐÃ KIỂM THỬ (PASS)"
        ),
        (
            3,
            "Sai lệch định dạng trường đối soát (Data Drift)",
            "Bản ghi tồn tại cả 2 đầu nhưng số điện thoại hoặc họ tên khác format (vd: +84 vs 09x).",
            "Làm tăng tỷ lệ lệch giả (False Drift) trong các đợt đối soát tự động.",
            "Thực hiện tiền xử lý chuỗi: TRIM khoảng trắng, ép chữ in hoa UPPER và chuẩn hóa đầu số điện thoại theo định dạng E.164 trước khi so khớp.",
            "DRIFT_PHONE_FMT",
            "ĐÃ KIỂM THỬ (PASS)"
        ),
        (
            4,
            "Tải đột biến theo đợt (Burst Traffic)",
            "Lưu lượng tăng đột biến > 150 requests trong 1 phút do batch update từ hệ thống trường học.",
            "Gây tràn hàng đợi, nghẽn tài nguyên CPU và tăng độ trễ Freshness.",
            "Phân loại khung giờ cao điểm (Peak Hours: 08h-10h, 14h-16h) trên Dashboard để theo dõi riêng và tối ưu tài nguyên hạ tầng.",
            "PERF_BURST_LOAD",
            "ĐÃ KIỂM THỬ (PASS)"
        ),
        (
            5,
            "Khuyết thiếu khóa đối chiếu (Missing Correlation)",
            "Trường correlation_key hoặc source_record_key bị rỗng (NULL).",
            "Không thể liên kết vết hành trình dữ liệu giữa EOS và DataHub.",
            "Kích hoạt quy tắc DQ_RULE_01_NULL_KEY, tự động cách ly bản ghi vào bảng lưu vết cảnh báo và không nạp vào tầng Fact.",
            "DQ_RULE_01",
            "ĐÃ KIỂM THỬ (PASS)"
        )
    ]

    for row_idx, row_values in enumerate(corner_cases, start=4):
        ws2.row_dimensions[row_idx].height = 40
        is_zebra = (row_idx % 2 == 1)
        row_fill = fill_zebra if is_zebra else fill_white

        for col_idx, val in enumerate(row_values, start=1):
            cell = ws2.cell(row=row_idx, column=col_idx, value=val)
            cell.border = cell_border
            cell.fill = row_fill

            if col_idx == 1:
                cell.font = font_cell_bold
                cell.alignment = align_center
            elif col_idx in [2, 3, 4, 5]:
                cell.font = font_cell
                cell.alignment = align_left
            elif col_idx == 6:
                cell.font = font_code
                cell.alignment = align_center
            elif col_idx == 7:
                cell.font = font_pass
                cell.fill = fill_pass
                cell.alignment = align_center

    ws2.freeze_panes = "C4"

    # =============================================================
    # SHEET 3: DATA INVENTORY (10 BẢNG NGUỒN)
    # =============================================================
    ws3 = wb.create_sheet(title="Danh Mục Bảng Dữ Liệu")
    ws3.views.sheetView[0].showGridLines = True

    # Banner Sheet 3
    ws3.merge_cells("A1:H1")
    ws3["A1"] = "DANH MỤC THỰC THỂ DỮ LIỆU & PHÂN LOẠI AN TOÀN THÔNG TIN (DATA INVENTORY)"
    ws3["A1"].font = font_main_title
    ws3["A1"].fill = fill_banner
    ws3["A1"].alignment = align_center
    ws3.row_dimensions[1].height = 28

    headers_ws3 = [
        ("STT", 6),
        ("Tên Bảng Dữ Liệu (Table Name)", 30),
        ("Nguồn / Vị Trí Lưu", 20),
        ("Khóa Chính (PK)", 18),
        ("Khóa Ngoại (FK)", 20),
        ("Số Bản Ghi (Snapshot)", 18),
        ("Cấp Độ An Toàn (PII)", 18),
        ("Mục Đích Sử Dụng Trong Hệ Thống", 38)
    ]

    for col_idx, (header_text, width) in enumerate(headers_ws3, start=1):
        cell = ws3.cell(row=3, column=col_idx, value=header_text)
        cell.font = font_tbl_header
        cell.fill = fill_header
        cell.alignment = align_center
        cell.border = header_border
        col_letter = get_column_letter(col_idx)
        ws3.column_dimensions[col_letter].width = width

    ws3.row_dimensions[3].height = 28

    inventory_data = [
        (1, "middleware_sync_runs", "Middleware DB", "run_key", "correlation_key", "1,131", "INTERNAL", "Bảng nghiệp vụ cốt lõi lưu từng lượt đồng bộ, trạng thái và thời gian."),
        (2, "middleware_sync_steps", "Middleware DB", "step_key", "run_key", "3,646", "INTERNAL", "Lưu vết chi tiết từng bước (Fetch, Transform, Store) trong một Run."),
        (3, "datahub_sync_logs", "DataHub DB", "sync_key", "-", "965", "INTERNAL", "Nhật ký thao tác UPSERT/INSERT tại tầng kho dữ liệu tập trung."),
        (4, "datahub_change_logs", "DataHub DB", "change_key", "sync_key", "9,612", "SENSITIVE (PII)", "Lưu vết lịch sử thay đổi từng trường dữ liệu cá nhân người dùng."),
        (5, "middleware_quality_rules", "Control Tower DB", "rule_key", "-", "12", "PUBLIC", "Danh mục các quy tắc kiểm tra chất lượng dữ liệu tự động."),
        (6, "middleware_quality_results", "Control Tower DB", "result_key", "rule_key, correlation_key", "2", "INTERNAL", "Kết quả ghi nhận các bản ghi vi phạm quy tắc dữ liệu."),
        (7, "middleware_reconciliation_runs", "Reconciliation DB", "recon_run_key", "-", "6", "INTERNAL", "Các đợt đối soát số lượng và chất lượng giữa nguồn và đích."),
        (8, "middleware_reconciliation_details", "Reconciliation DB", "detail_key", "recon_run_key", "154", "SENSITIVE (PII)", "Danh sách các bản ghi phát hiện có sự sai khác (mismatch)."),
        (9, "middleware_reconciliation_field_diffs", "Reconciliation DB", "diff_key", "detail_key", "158", "SENSITIVE (PII)", "Chi tiết từng cặp trường và giá trị bị lệch giữa nguồn và đích."),
        (10, "control_tower_90d_20261120.xlsx", "Export Snapshot", "-", "-", "6 Sheets", "INTERNAL", "File snapshot 90 ngày phục vụ báo cáo định kỳ và đối soát nhanh.")
    ]

    for row_idx, row_values in enumerate(inventory_data, start=4):
        ws3.row_dimensions[row_idx].height = 30
        is_zebra = (row_idx % 2 == 1)
        row_fill = fill_zebra if is_zebra else fill_white

        for col_idx, val in enumerate(row_values, start=1):
            cell = ws3.cell(row=row_idx, column=col_idx, value=val)
            cell.border = cell_border
            cell.fill = row_fill

            if col_idx == 1:
                cell.font = font_cell_bold
                cell.alignment = align_center
            elif col_idx == 2:
                cell.font = font_code
                cell.alignment = align_left
            elif col_idx in [3, 4, 5]:
                cell.font = font_cell
                cell.alignment = align_center
            elif col_idx == 6:
                cell.font = font_cell_bold
                cell.alignment = align_right
            elif col_idx == 7:
                cell.alignment = align_center
                if "PII" in str(val):
                    cell.font = font_highlight
                    cell.fill = fill_highlight
                else:
                    cell.font = font_cell
            elif col_idx == 8:
                cell.font = font_cell
                cell.alignment = align_left

    ws3.freeze_panes = "C4"

    # Save workbook
    wb.save(filepath)
    print(f"Successfully generated: {filepath}")

if __name__ == "__main__":
    out_path1 = r"d:\ThucTap\project\docs\02_KPI_DICTIONARY.xlsx"
    out_path2 = r"d:\ThucTap\project\data\02_KPI_DICTIONARY.xlsx"
    create_kpi_workbook(out_path1)
    create_kpi_workbook(out_path2)
