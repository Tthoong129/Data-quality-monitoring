@echo off
REM ============================================================================
REM SMART EDTECH PLATFORM - WINDOWS TASK SCHEDULER DAILY ETL RUNNER
REM File: scripts/run_daily_etl.bat
REM ============================================================================

echo ======================================================================
echo DANG KHOI CHAY TAC VU TU DONG HOA PIPELINE ETL VA KIEM THU DATA QUALITY
echo Thoi diem khoi chay: %DATE% %TIME%
echo ======================================================================

cd /d "D:\ThucTap\project"

python scripts/scheduler_automation.py

if %ERRORLEVEL% EQU 0 (
    echo [SUCCESS] Tac vu ETL hoan tat xuat sac vao luc: %TIME%
) else (
    echo [ERROR] Phat hien loi trong qua trinh thuc thi! Ma loi: %ERRORLEVEL%
)

exit /b %ERRORLEVEL%
