"""Date Dimension Generator for Power BI and Analytics.
Task: DA-BTT-30 (Continuous Date table with standard calendar hierarchy).
Author: Bui Tan Thong (2001210999) - Class 14DHTH09
"""
import os
import pandas as pd
import duckdb

DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
DUCKDB_PATH = os.path.join(DATA_DIR, "control_tower.duckdb")


def generate_date_dimension(start_date="2026-01-01", end_date="2026-12-31"):
    """Generates continuous date dimension with standard BI attributes."""
    dates = pd.date_range(start=start_date, end=end_date, freq="D")
    df_date = pd.DataFrame({"full_date": dates})
    
    df_date["date_key"] = df_date["full_date"].dt.strftime("%Y%m%d").astype(int)
    df_date["year"] = df_date["full_date"].dt.year
    df_date["quarter"] = df_date["full_date"].dt.quarter
    df_date["quarter_name"] = "Q" + df_date["quarter"].astype(str) + " " + df_date["year"].astype(str)
    df_date["month"] = df_date["full_date"].dt.month
    df_date["month_name"] = df_date["full_date"].dt.strftime("%B")
    df_date["month_short"] = df_date["full_date"].dt.strftime("%b")
    df_date["month_year"] = df_date["full_date"].dt.strftime("%m/%Y")
    df_date["week_of_year"] = df_date["full_date"].dt.isocalendar().week
    df_date["day_of_month"] = df_date["full_date"].dt.day
    df_date["day_of_week"] = df_date["full_date"].dt.dayofweek + 1  # 1 = Monday
    df_date["day_name"] = df_date["full_date"].dt.strftime("%A")
    df_date["is_weekend"] = df_date["day_of_week"].isin([6, 7])
    
    # Export to CSV and DuckDB
    csv_path = os.path.join(DATA_DIR, "Dim_Date.csv")
    df_date.to_csv(csv_path, index=False, encoding="utf-8-sig")
    
    con = duckdb.connect(DUCKDB_PATH)
    con.execute("CREATE OR REPLACE TABLE Dim_Date AS SELECT * FROM df_date")
    con.close()
    
    print(f"Dim_Date generated: {len(df_date)} rows from {start_date} to {end_date}")
    return df_date


if __name__ == "__main__":
    generate_date_dimension()
