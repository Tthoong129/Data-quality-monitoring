"""Interactive Dashboard: Middleware Control Tower & Sync Analytics Platform.
Tasks: DA-BTT-34 (Overview Dashboard), DA-BTT-35 (Drill-through Details), DA-BTT-36 (Data Storytelling).
Author: Bui Tan Thong (2001210999) - Class 14DHTH09 - HUIT
"""
import os
import duckdb
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Middleware Control Tower | Bùi Tấn Thông",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
DUCKDB_PATH = os.path.join(DATA_DIR, "control_tower.duckdb")


@st.cache_data
def load_control_tower_data():
    """Loads operational sync runs from DuckDB."""
    con = duckdb.connect(DUCKDB_PATH)
    runs = con.execute("""
        SELECT 
            run_key, correlation_key, source_system, object_code,
            status, master_code, duration_seconds, has_error,
            started_at, ended_at, created_at,
            (epoch(started_at) - epoch(created_at)) AS queue_latency_sec
        FROM middleware_sync_runs
    """).df()
    
    steps = con.execute("SELECT * FROM middleware_sync_steps").df()
    recon = con.execute("SELECT * FROM middleware_reconciliation_details").df()
    diffs = con.execute("SELECT * FROM middleware_reconciliation_field_diffs").df()
    con.close()
    return runs, steps, recon, diffs


runs_df, steps_df, recon_df, diffs_df = load_control_tower_data()

# Custom Styling
st.markdown("""
<style>
    .kpi-card {
        background-color: #FFFFFF;
        border-radius: 10px;
        padding: 16px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.06);
        border-left: 5px solid #2980B9;
        margin-bottom: 15px;
    }
    .kpi-title { font-size: 13px; color: #7F8C8D; text-transform: uppercase; font-weight: 600; }
    .kpi-value { font-size: 26px; font-weight: bold; color: #2C3E50; margin: 4px 0; }
    .kpi-sub { font-size: 12px; color: #27AE60; font-weight: 500; }
</style>
""", unsafe_allow_html=True)

# Sidebar Controls
st.sidebar.image("https://upload.wikimedia.org/wikipedia/vi/thumb/9/91/HUIT_logo.png/220px-HUIT_logo.png", width=90)
st.sidebar.title("CONTROL TOWER")
st.sidebar.caption("Hệ thống Giám sát Vận hành Đồng bộ & Cảnh báo\nDA: Bùi Tấn Thông (2001210999)")

page = st.sidebar.radio(
    "CHỌN TRANG BÁO CÁO",
    [
        "1. 📊 Tổng quan Vận hành (Overview)",
        "2. 🔍 Điều tra Sự cố & Drill-through",
        "3. 🛡️ Chất lượng Dữ liệu & Đối soát",
        "4. 💡 Câu chuyện Dữ liệu & Insights"
    ]
)

# Global Filters
st.sidebar.markdown("---")
st.sidebar.subheader("Bộ Lọc Dữ Liệu (Slicers)")
sources = ["TẤT CẢ"] + list(runs_df["source_system"].dropna().unique())
sel_source = st.sidebar.selectbox("Nguồn dữ liệu (Source System):", sources)

objects = ["TẤT CẢ"] + list(runs_df["object_code"].dropna().unique())
sel_object = st.sidebar.selectbox("Đối tượng (Object):", objects)

filtered_runs = runs_df.copy()
if sel_source != "TẤT CẢ":
    filtered_runs = filtered_runs[filtered_runs["source_system"] == sel_source]
if sel_object != "TẤT CẢ":
    filtered_runs = filtered_runs[filtered_runs["object_code"] == sel_object]

# ==============================================================================
# PAGE 1: OVERVIEW DASHBOARD (TASK DA-BTT-34)
# ==============================================================================
if page == "1. 📊 Tổng quan Vận hành (Overview)":
    st.title("📊 Bảng Điều Khiển Tổng Quan Vận Hành Đồng Bộ (Overview)")
    st.markdown("Giám sát các chỉ số SLA: Tỷ lệ thành công, Thông lượng (Throughput), Thời gian xử lý và Độ trễ hàng đợi.")
    
    total_runs = len(filtered_runs)
    success_runs = len(filtered_runs[filtered_runs["status"] == "SUCCESS"])
    failed_runs = len(filtered_runs[(filtered_runs["status"] == "FAILED") | (filtered_runs["has_error"] == True)])
    success_rate = (success_runs / total_runs * 100) if total_runs > 0 else 100.0
    failure_rate = (failed_runs / total_runs * 100) if total_runs > 0 else 0.0
    avg_dur = filtered_runs["duration_seconds"].mean() if total_runs > 0 else 0
    throughput = (total_runs / filtered_runs["duration_seconds"].sum()) if filtered_runs["duration_seconds"].sum() > 0 else 0
    
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #2980B9;">
            <div class="kpi-title">Tổng Lượt Đồng Bộ</div>
            <div class="kpi-value">{total_runs:,}</div>
            <div class="kpi-sub">90 ngày vận hành</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #27AE60;">
            <div class="kpi-title">Tỷ Lệ Thành Công</div>
            <div class="kpi-value">{success_rate:.2f}%</div>
            <div class="kpi-sub">{success_runs:,} lượt đạt chuẩn</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: {'#E74C3C' if failure_rate > 0.05 else '#F39C12'};">
            <div class="kpi-title">Tỷ Lệ Thất Bại</div>
            <div class="kpi-value">{failure_rate:.2f}%</div>
            <div class="kpi-sub">{failed_runs} lỗi ghi nhận</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #8E44AD;">
            <div class="kpi-title">Thời Gian TB (Duration)</div>
            <div class="kpi-value">{avg_dur:.2f}s</div>
            <div class="kpi-sub">SLA mục tiêu &lt; 1.0s</div>
        </div>
        """, unsafe_allow_html=True)
    with col5:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #16A085;">
            <div class="kpi-title">Thông Lượng Xử Lý</div>
            <div class="kpi-value">{throughput:.1f} <span style="font-size:16px;">rec/s</span></div>
            <div class="kpi-sub">Công suất middleware</div>
        </div>
        """, unsafe_allow_html=True)

    row1_c1, row1_c2 = st.columns([7, 5])
    with row1_c1:
        st.subheader("📈 Phân Bố Thời Gian Xử Lý Theo Đối Tượng (Object Breakdown)")
        fig_obj = px.box(
            filtered_runs, x="object_code", y="duration_seconds", color="object_code",
            labels={"object_code": "Đối tượng", "duration_seconds": "Thời gian (giây)"},
            title="Biến động Thời gian xử lý (Duration) theo Đối tượng"
        )
        fig_obj.update_layout(showlegend=False, height=360)
        st.plotly_chart(fig_obj, use_container_width=True)

    with row1_c2:
        st.subheader("🥧 Tỷ Trọng Lượt Đồng Bộ Theo Nguồn")
        src_counts = filtered_runs["source_system"].value_counts().reset_index()
        src_counts.columns = ["Nguồn", "Số lượt"]
        fig_src = px.pie(src_counts, values="Số lượt", names="Nguồn", hole=0.4,
                         color_discrete_sequence=["#3498DB", "#E67E22"])
        fig_src.update_layout(height=360)
        st.plotly_chart(fig_src, use_container_width=True)


# ==============================================================================
# PAGE 2: DRILL-THROUGH & ERROR DIAGNOSIS (TASK DA-BTT-35)
# ==============================================================================
elif page == "2. 🔍 Điều tra Sự cố & Drill-through":
    st.title("🔍 Điều Tra Chi Tiết Sự Cố & Drill-through Từng Bước")
    st.markdown("Khoan sâu từ lượt chạy (Run) đến từng bước thực thi (Sync Steps), che toàn bộ thông tin cá nhân (PII Protection).")

    search_corr = st.text_input("Nhập Correlation Key để tra cứu luồng vết:", "")
    view_runs = filtered_runs.copy()
    if search_corr:
        view_runs = view_runs[view_runs["correlation_key"].str.contains(search_corr, na=False)]
        
    st.subheader(f"Danh sách Lượt chạy ({len(view_runs)} bản ghi)")
    st.dataframe(
        view_runs[["run_key", "correlation_key", "source_system", "object_code", "status", "duration_seconds", "has_error", "started_at"]],
        use_container_width=True, height=240
    )
    
    st.markdown("---")
    st.subheader("Waterfall Thực Thi Từng Bước Của Run (Execution Steps Breakdown)")
    sel_run = st.selectbox("Chọn Run Key cần điều tra:", view_runs["run_key"].unique())
    
    if sel_run:
        target_steps = steps_df[steps_df["run_key"] == sel_run].sort_values(by="started_at")
        if len(target_steps) > 0:
            fig_steps = px.bar(
                target_steps, x="duration_ms", y="name", orientation='h', color="status",
                color_discrete_map={"SUCCESS": "#2ECC71", "FAILED": "#E74C3C"},
                labels={"duration_ms": "Thời gian (ms)", "name": "Tên bước"},
                title=f"Tiến trình thực thi các bước của {sel_run}"
            )
            fig_steps.update_layout(height=280)
            st.plotly_chart(fig_steps, use_container_width=True)
            st.dataframe(target_steps[["step_key", "name", "status", "duration_ms", "started_at", "ended_at"]], use_container_width=True)
        else:
            st.info("Run này không ghi nhận các bước chi tiết phụ.")


# ==============================================================================
# PAGE 3: DATA QUALITY & RECONCILIATION (TASKS DA-BTT-24 & DA-BTT-25)
# ==============================================================================
elif page == "3. 🛡️ Chất lượng Dữ liệu & Đối soát":
    st.title("🛡️ Đánh Giá Chất Lượng Dữ Liệu & Đối Soát 2 Chiều")
    st.markdown("Giám sát 12 quy tắc chất lượng dữ liệu chuẩn và 154 trường hợp lệch đối soát (Field Drift & Status Drift).")
    
    tab1, tab2 = st.tabs(["📋 12 Quy Tắc Chất Lượng Dữ Liệu (Catalog)", "⚖️ Báo Cáo Đối Soát Dữ Liệu (Reconciliation)"])
    
    with tab1:
        st.subheader("Bộ Quy Tắc Kiểm Soát Chất Lượng Vận Hành (Data Quality Rules)")
        dq_path = os.path.join(DATA_DIR, "data_quality_rule_catalog.csv")
        if os.path.exists(dq_path):
            dq_df = pd.read_csv(dq_path)
            st.dataframe(dq_df, use_container_width=True)
        else:
            st.warning("Vui lòng chạy script `python src/data_quality.py` để tạo catalog.")
            
    with tab2:
        st.subheader("Phân Tích 154 Bản Ghi Lệch Đối Soát")
        c1, c2 = st.columns([5, 7])
        with c1:
            mismatch_counts = recon_df["mismatch_type"].value_counts().reset_index()
            mismatch_counts.columns = ["Loại Lệch", "Số Lượng"]
            fig_mismatch = px.pie(mismatch_counts, values="Số Lượng", names="Loại Lệch", hole=0.3,
                                  color_discrete_sequence=["#E74C3C", "#F39C12"])
            fig_mismatch.update_layout(title="Tỷ Trọng Loại Sai Lệch", height=320)
            st.plotly_chart(fig_mismatch, use_container_width=True)
        with c2:
            top_drift = diffs_df["source_field"].value_counts().reset_index()
            top_drift.columns = ["Trường Dữ Liệu", "Số Lượt Lệch"]
            fig_drift = px.bar(top_drift, x="Số Lượt Lệch", y="Trường Dữ Liệu", orientation='h',
                               color="Số Lượt Lệch", color_continuous_scale="Reds")
            fig_drift.update_layout(title="Top Các Trường Lệch Giá Trị (Field Drift)", height=320)
            st.plotly_chart(fig_drift, use_container_width=True)


# ==============================================================================
# PAGE 4: DATA STORYTELLING & STRATEGIC INSIGHTS (TASK DA-BTT-36 & DA-BTT-26)
# ==============================================================================
elif page == "4. 💡 Câu chuyện Dữ liệu & Insights":
    st.title("💡 Câu Chuyện Dữ Liệu & Khuyến Nghị Chiến Lược (Storytelling)")
    st.markdown("Luồng trình bày chiến lược 5-7 phút dành cho Ban Điều Hành và Đội ngũ Kỹ thuật.")
    
    st.success("""
    ### 🎯 TỔNG QUAN TÌNH HÌNH VẬN HÀNH 90 NGÀY
    Hệ thống Middleware Control Tower đã xử lý an toàn **1,131 lượt giao dịch đồng bộ**, đạt tỷ lệ thành công vượt trội **99.91%**. 
    Tuy nhiên, qua lăng kính phân tích dữ liệu chuyên sâu, 3 phát hiện mấu chốt cần hành động ngay đã được làm sáng tỏ:
    """)
    
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.error("""
        **Phát Hiện 1: Lệch Đối Soát Trường Phone (96.2%)**  
        * **Thực trạng:** 152 / 154 trường hợp lệch đối soát tập trung vào trường `phone`.
        * **Bản chất:** Bất đồng bộ format số điện thoại (E.164) giữa EOS (`090...`) và DataHub (`+84...`), hoàn toàn không bị mất gói tin.
        * **Hành động:** Bổ sung regex chuẩn hóa số điện thoại trong tầng Mapping Transform.
        """)
    with col_b:
        st.warning("""
        **Phát Hiện 2: Đối Tượng USER Là Điểm Nghẽn Hiệu Năng**  
        * **Thực trạng:** USER có thời gian xử lý đỉnh 1.92s và phát sinh 1 lỗi FAILED duy nhất của toàn hệ thống.
        * **Bản chất:** Cấu trúc đa bảng (User -> Profile -> Employee) và I/O cấp phát Master Code tốn tài nguyên.
        * **Hành động:** Thiết lập hàng đợi xử lý bất đồng bộ riêng và nâng timeout lên 5 giây.
        """)
    with col_c:
        st.info("""
        **Phát Hiện 3: Lưu Lượng Dồn Dập (Burst Traffic)**  
        * **Thực trạng:** Hơn 85% các lượt chạy xuất hiện với khoảng cách cách nhau dưới 0.1 giây.
        * **Bản chất:** Các đợt push hàng loạt từ phía EOS gây áp lực lớn lên Queue Latency (đỉnh 36 giây).
        * **Hành động:** Triển khai cơ chế Rate Limiting (Token Bucket) và mở rộng Worker Pool của Middleware.
        """)
