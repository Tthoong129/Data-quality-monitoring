@echo off
chcp 65001 > nul
echo ===============================================================================
echo   DỰ ÁN THỰC TẬP: MIDDLEWARE CONTROL TOWER - SINH VIÊN BÙI TẤN THÔNG (14DHTH09)
echo   ĐANG KHỞI ĐỘNG STREAMLIT DASHBOARD TẠI: http://127.0.0.1:8501
echo ===============================================================================
streamlit run "%~dp0app\app.py" --server.port 8501
pause
