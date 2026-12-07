"""
Smart EdTech Pod & Analytics Platform
Tao toan bo cac hinh ve so do kien truc cho Bao cao Thuc tap
File: scripts/generate_all_report_figures.py
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

FIG_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reports", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'

# 1. HINH 2.1: SO DO ERD 16 THUC THE (8 BANG GOC + 8 BANG LOG)
def draw_erd_diagram():
    fig, ax = plt.subplots(figsize=(14, 8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    
    # Title
    ax.text(50, 96, "KIẾN TRÚC CƠ SỞ DỮ LIỆU CHUẨN 3NF & AUDIT LOG JSONB (16 THỰC THỂ)", 
            fontsize=13, fontweight='bold', ha='center', color='#0F172A')
    ax.text(50, 93, "Hệ thống Quản lý Học tập Nhóm Smart EdTech Pod | ETECHS & HUIT", 
            fontsize=10, ha='center', color='#64748B')
    
    # Operational tables (left) & Log tables (right)
    tables_op = [
        ("student_pod", "PK: id\npod_name, max_capacity\npod_status, created_at", 15, 75, "#2563EB"),
        ("learning_profile", "PK: id, FK: pod_id\nstudent_code, full_name\ncurrent_level, study_hours", 15, 53, "#2563EB"),
        ("learning_path", "PK: id, FK: profile_id\ntitle, category\ndifficulty_level, hours", 15, 31, "#2563EB"),
        ("learning_goal", "PK: id, FK: profile_id\nsubject_code, title\nprogress_percent, score", 15, 9, "#2563EB"),
        ("post", "PK: id, FK: profile_id\npod_id, title, content\npost_type, created_at", 48, 75, "#0D9488"),
        ("post_comment", "PK: id, FK: post_id\nprofile_id, parent_id\ncontent, is_accepted", 48, 53, "#0D9488"),
        ("assignment", "PK: id, FK: pod_id\ntitle, total_points\ndue_date, created_at", 48, 31, "#7C3AED"),
        ("assignment_submission", "PK: id, FK: assignment_id\nprofile_id, score\nattempt_count, submitted_at", 48, 9, "#7C3AED"),
    ]
    
    tables_log = [
        ("student_pod_log", 82, 75),
        ("learning_profile_log", 82, 53),
        ("learning_path_log", 82, 31),
        ("learning_goal_log", 82, 9),
        ("post_log", 82, 85),
        ("post_comment_log", 82, 63),
        ("assignment_log", 82, 41),
        ("assignment_submission_log", 82, 19),
    ]

    for name, fields, x, y, col in tables_op:
        rect = patches.FancyBboxPatch((x-12, y-8), 24, 16, boxstyle="round,pad=1.2", 
                                      ec=col, fc="#F8FAFC", lw=2)
        ax.add_patch(rect)
        # Header box
        hdr = patches.FancyBboxPatch((x-12, y+4), 24, 4, boxstyle="round,pad=0.2", 
                                     ec=col, fc=col, lw=1)
        ax.add_patch(hdr)
        ax.text(x, y+6, name, fontsize=8.5, fontweight='bold', ha='center', color='white')
        ax.text(x, y-1, fields, fontsize=7, ha='center', color='#1E293B')
        
    # Draw Log boxes
    for name, x, y in [
        ("student_pod_log", 82, 79),
        ("learning_profile_log", 82, 68),
        ("learning_path_log", 82, 57),
        ("learning_goal_log", 82, 46),
        ("post_log", 82, 35),
        ("post_comment_log", 82, 24),
        ("assignment_log", 82, 13),
        ("assignment_submission_log", 82, 2),
    ]:
        rect = patches.FancyBboxPatch((x-13, y-4), 26, 8, boxstyle="round,pad=0.8", 
                                      ec="#DC2626", fc="#FEF2F2", lw=1.5, ls="--")
        ax.add_patch(rect)
        ax.text(x, y+1.5, name, fontsize=7.5, fontweight='bold', ha='center', color='#991B1B')
        ax.text(x, y-1.5, "log_id, record_id, action\nold_data, new_data (JSONB)", fontsize=6.5, ha='center', color='#7F1D1D')

    # Arrows representing triggers
    ax.annotate("", xy=(69, 79), xytext=(27, 75), arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.2, ls=":"))
    ax.annotate("", xy=(69, 68), xytext=(27, 53), arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.2, ls=":"))
    ax.annotate("", xy=(69, 57), xytext=(27, 31), arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.2, ls=":"))
    ax.annotate("", xy=(69, 46), xytext=(27, 9), arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.2, ls=":"))
    ax.text(70, 92, "HỆ THỐNG 8 BẢNG KIỂM TOÁN _LOG\n(Lưu Snapshot JSONB tự động qua Trigger)", 
            fontsize=8.5, fontweight='bold', ha='center', color='#991B1B')

    plt.tight_layout()
    out_path = os.path.join(FIG_DIR, "erd_16_tables_architecture.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f" -> Da luu so do ERD tai: {out_path}")

# 2. HINH 2.5: SO DO KHO DU LIEU STAR SCHEMA (DWH ARCHITECTURE)
def draw_star_schema_diagram():
    fig, ax = plt.subplots(figsize=(14, 8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    
    ax.text(50, 96, "MÔ HÌNH KHO DỮ LIỆU ĐA CHIỀU STAR SCHEMA (OLAP DATA WAREHOUSE)", 
            fontsize=13, fontweight='bold', ha='center', color='#0F172A')
    ax.text(50, 93, "3 Fact Tables kết nối N:1 với 5 Dimension Tables | Nền tảng Power BI Analytics", 
            fontsize=10, ha='center', color='#64748B')
    
    # 3 Fact tables in the center
    facts = [
        ("Fact_LearningProgress", "PK: progress_fact_key\nFK: student_key, topic_key\nFK: date_key\nprogress_percent, target_score\nvelocity_percent_per_day", 50, 68, "#1E3A8A"),
        ("Fact_Submissions", "PK: submission_fact_key\nFK: student_key, date_key\nscore, is_passed\nattempt_count, submitted_at", 50, 44, "#065F46"),
        ("Fact_CommunityEngagement", "PK: community_fact_key\nFK: student_key, date_key\nactivity_type, engagement_points\nis_accepted_answer, thread_depth", 50, 20, "#581C87"),
    ]
    
    for name, fields, x, y, col in facts:
        rect = patches.FancyBboxPatch((x-14, y-8), 28, 16, boxstyle="round,pad=1.2", 
                                      ec=col, fc="#F8FAFC", lw=2)
        ax.add_patch(rect)
        hdr = patches.FancyBboxPatch((x-14, y+4), 28, 4, boxstyle="round,pad=0.2", 
                                     ec=col, fc=col, lw=1)
        ax.add_patch(hdr)
        ax.text(x, y+6, name, fontsize=8.5, fontweight='bold', ha='center', color='white')
        ax.text(x, y-1, fields, fontsize=7, ha='center', color='#0F172A')

    # Dimensions on Left & Right
    dims = [
        ("Dim_Student", "PK: student_key\nstudent_code, full_name\npod_key, current_level\ntarget_field, study_hours", 15, 60, "#2563EB"),
        ("Dim_Date", "PK: date_key (YYYYMMDD)\nfull_date, day_name\ncalendar_week, month_name\ncalendar_quarter, is_weekend", 15, 26, "#D97706"),
        ("Dim_Topic", "PK: topic_key\nsubject_code, topic_name\ncategory, difficulty_level", 85, 68, "#059669"),
        ("Dim_Priority", "PK: priority_key\npriority_level, sla_days\nweight_multiplier", 85, 44, "#DC2626"),
        ("Dim_Pod", "PK: pod_key\npod_name, max_capacity\nmentor_id, pod_status", 85, 20, "#4F46E5"),
    ]
    
    for name, fields, x, y, col in dims:
        rect = patches.FancyBboxPatch((x-12, y-7), 24, 14, boxstyle="round,pad=1.0", 
                                      ec=col, fc="#FFFFFF", lw=1.8)
        ax.add_patch(rect)
        hdr = patches.FancyBboxPatch((x-12, y+3.5), 24, 3.5, boxstyle="round,pad=0.2", 
                                     ec=col, fc=col, lw=1)
        ax.add_patch(hdr)
        ax.text(x, y+5.2, name, fontsize=8, fontweight='bold', ha='center', color='white')
        ax.text(x, y-1.5, fields, fontsize=6.8, ha='center', color='#1E293B')
        
    # Arrows Fact <-> Dim
    ax.annotate("", xy=(36, 68), xytext=(27, 60), arrowprops=dict(arrowstyle="<-", color="#2563EB", lw=1.5))
    ax.annotate("", xy=(36, 44), xytext=(27, 60), arrowprops=dict(arrowstyle="<-", color="#2563EB", lw=1.5))
    ax.annotate("", xy=(36, 20), xytext=(27, 60), arrowprops=dict(arrowstyle="<-", color="#2563EB", lw=1.5))
    ax.annotate("", xy=(36, 68), xytext=(27, 26), arrowprops=dict(arrowstyle="<-", color="#D97706", lw=1.5))
    ax.annotate("", xy=(36, 44), xytext=(27, 26), arrowprops=dict(arrowstyle="<-", color="#D97706", lw=1.5))
    ax.annotate("", xy=(36, 20), xytext=(27, 26), arrowprops=dict(arrowstyle="<-", color="#D97706", lw=1.5))
    
    ax.annotate("", xy=(64, 68), xytext=(73, 68), arrowprops=dict(arrowstyle="<-", color="#059669", lw=1.5))
    ax.annotate("", xy=(64, 44), xytext=(73, 44), arrowprops=dict(arrowstyle="<-", color="#DC2626", lw=1.5))
    ax.annotate("", xy=(64, 20), xytext=(73, 20), arrowprops=dict(arrowstyle="<-", color="#4F46E5", lw=1.5))
    
    plt.tight_layout()
    out_path = os.path.join(FIG_DIR, "star_schema_architecture.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f" -> Da luu so do Star Schema tai: {out_path}")

# 3. HINH 2.13: TOI UU HIEU NANG EXPLAIN ANALYZE BENCHMARK
def draw_explain_benchmark():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    
    methods = [
        "Chưa tối ưu\n(Sequential Scan)",
        "Tạo B-Tree đơn lẻ\n(Index Scan)",
        "Partitioning + Composite\n(Index Scan + Pruning)"
    ]
    latencies = [1240.50, 185.20, 0.15]
    colors = ['#EF4444', '#F59E0B', '#10B981']
    
    bars = ax.bar(methods, latencies, color=colors, width=0.45, edgecolor='#0F172A', linewidth=1.2)
    
    ax.set_yscale('log')
    ax.set_ylabel('Thời gian thực thi truy vấn (ms - Log scale)', fontsize=10, fontweight='bold')
    ax.set_title('KẾT QUẢ TỐI ƯU HÓA HIỆU NĂNG TRUY VẤN POSTGRESQL (EXPLAIN ANALYZE)', fontsize=11, fontweight='bold', pad=15)
    
    ax.axhline(y=150, color='#EF4444', linestyle='--', linewidth=1.5, label='Mục tiêu SLA đề tài (< 150ms)')
    
    for bar, val in zip(bars, latencies):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2.0, height * 1.35, f"{val:.2f} ms",
                ha='center', va='bottom', fontsize=9.5, fontweight='bold')
        
    ax.text(2, 0.45, "- 99.98% Latency\n(Nhanh gấp 8,270 lần)", ha='center', fontsize=8.5, color='#047857', fontweight='bold')
    
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.legend(loc='upper right', frameon=True)
    
    plt.tight_layout()
    out_path = os.path.join(FIG_DIR, "explain_analyze_benchmark.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f" -> Da luu bieu do EXPLAIN ANALYZE tai: {out_path}")

# 4. HINH 2.2: LUONG DU LIEU AUDIT LOG TRIGGER
def draw_trigger_audit_flow():
    fig, ax = plt.subplots(figsize=(12, 5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    
    ax.text(50, 93, "CƠ CHẾ LƯU VẾT KIỂM TOÁN TỰ ĐỘNG BẰNG PL/PGSQL TRIGGER & JSONB", 
            fontsize=12, fontweight='bold', ha='center', color='#0F172A')
    
    steps = [
        ("Ứng dụng Client / API", "Thực hiện INSERT / UPDATE / DELETE\ntrên 8 bảng nghiệp vụ chuẩn 3NF", 15, 50, "#2563EB"),
        ("PostgreSQL Engine", "Kích hoạt Trigger BEFORE/AFTER\nGọi fn_generic_audit_logger()", 40, 50, "#D97706"),
        ("Hàm tính Changed Fields", "fn_compute_changed_fields()\nSo sánh old_data vs new_data (JSONB)", 65, 50, "#059669"),
        ("Bảng Lịch sử _LOG", "Ghi log_id, record_id, action,\nchanged_fields, logged_at an toàn", 90, 50, "#DC2626")
    ]
    
    for title, desc, x, y, col in steps:
        rect = patches.FancyBboxPatch((x-10, y-14), 20, 28, boxstyle="round,pad=1.0", 
                                      ec=col, fc="#F8FAFC", lw=2)
        ax.add_patch(rect)
        hdr = patches.FancyBboxPatch((x-10, y+6), 20, 8, boxstyle="round,pad=0.2", 
                                     ec=col, fc=col, lw=1)
        ax.add_patch(hdr)
        ax.text(x, y+10, title, fontsize=8, fontweight='bold', ha='center', color='white')
        ax.text(x, y-4, desc, fontsize=6.8, ha='center', color='#1E293B')

    ax.annotate("", xy=(29, 50), xytext=(25, 50), arrowprops=dict(arrowstyle="->", color="#0F172A", lw=2))
    ax.annotate("", xy=(54, 50), xytext=(50, 50), arrowprops=dict(arrowstyle="->", color="#0F172A", lw=2))
    ax.annotate("", xy=(79, 50), xytext=(75, 50), arrowprops=dict(arrowstyle="->", color="#0F172A", lw=2))

    plt.tight_layout()
    out_path = os.path.join(FIG_DIR, "trigger_audit_log_flow.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f" -> Da luu so do Trigger Flow tai: {out_path}")

if __name__ == "__main__":
    draw_erd_diagram()
    draw_star_schema_diagram()
    draw_explain_benchmark()
    draw_trigger_audit_flow()
    print("HOAN TAT KHOI TAO TOAN BO HINH VE!")
