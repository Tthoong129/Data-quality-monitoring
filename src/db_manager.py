"""Database Manager for Middleware Control Tower Analytics.
Supports both DuckDB and SQLite for local analytical queries (Task DA-BTT-15).
"""
import os
import sqlite3
import pandas as pd
import duckdb

DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
DUCKDB_PATH = os.path.join(DATA_DIR, "control_tower.duckdb")
SQLITE_PATH = os.path.join(DATA_DIR, "control_tower.sqlite")

MIDDLEWARE_DIR = os.path.join(DATA_DIR, "Private_DATA", "training_data_middleware")
DATAHUB_DIR = os.path.join(DATA_DIR, "Private_DATA", "training_data_datahub")
CSV_POWERBI_DIR = os.path.join(DATA_DIR, "CSV_PowerBI_SQL")


def get_csv_sources():
    """Collects all CSV files and their target table names."""
    sources = {}
    
    # Middleware tables
    if os.path.exists(MIDDLEWARE_DIR):
        for f in os.listdir(MIDDLEWARE_DIR):
            if f.endswith(".csv"):
                table_name = f.replace(".csv", "")
                sources[table_name] = os.path.join(MIDDLEWARE_DIR, f)
                
    # DataHub tables
    if os.path.exists(DATAHUB_DIR):
        for f in os.listdir(DATAHUB_DIR):
            if f.endswith(".csv"):
                table_name = f.replace(".csv", "")
                sources[table_name] = os.path.join(DATAHUB_DIR, f)
                
    return sources


def init_duckdb(db_path=DUCKDB_PATH):
    """Initializes DuckDB database by importing all CSV files."""
    con = duckdb.connect(db_path)
    sources = get_csv_sources()
    
    row_counts = {}
    for table_name, csv_path in sources.items():
        # Load CSV using DuckDB's fast read_csv_auto
        normalized_path = csv_path.replace("\\", "/")
        con.execute(f"CREATE OR REPLACE TABLE {table_name} AS SELECT * FROM read_csv_auto('{normalized_path}', header=True);")
        count = con.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
        row_counts[table_name] = count
        
    con.close()
    return row_counts


def init_sqlite(db_path=SQLITE_PATH):
    """Initializes SQLite database by importing all CSV files."""
    con = sqlite3.connect(db_path)
    sources = get_csv_sources()
    
    row_counts = {}
    for table_name, csv_path in sources.items():
        df = pd.read_csv(csv_path)
        df.to_sql(table_name, con, if_exists="replace", index=False)
        cur = con.cursor()
        cur.execute(f"SELECT COUNT(*) FROM {table_name}")
        row_counts[table_name] = cur.fetchone()[0]
        
    con.close()
    return row_counts


def query_duckdb(query, db_path=DUCKDB_PATH):
    """Executes a SQL query on DuckDB and returns a pandas DataFrame."""
    con = duckdb.connect(db_path)
    df = con.execute(query).df()
    con.close()
    return df


def query_sqlite(query, db_path=SQLITE_PATH):
    """Executes a SQL query on SQLite and returns a pandas DataFrame."""
    con = sqlite3.connect(db_path)
    df = pd.read_sql_query(query, con)
    con.close()
    return df


if __name__ == "__main__":
    print("Initializing DuckDB...")
    ddb_counts = init_duckdb()
    for t, c in ddb_counts.items():
        print(f"  [DuckDB] {t}: {c:,} rows")
        
    print("\nInitializing SQLite...")
    sql_counts = init_sqlite()
    for t, c in sql_counts.items():
        print(f"  [SQLite] {t}: {c:,} rows")
