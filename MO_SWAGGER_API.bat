@echo off
chcp 65001 > nul
echo ===============================================================================
echo   DỰ ÁN THỰC TẬP: MIDDLEWARE CONTROL TOWER - SINH VIÊN BÙI TẤN THÔNG (14DHTH09)
echo   ĐANG KHỞI ĐỘNG SWAGGER UI API SERVER TẠI: http://127.0.0.1:8000/docs
echo ===============================================================================
start "" "http://127.0.0.1:8000/docs"
python "%~dp0scripts\run_swagger_api.py"
pause
