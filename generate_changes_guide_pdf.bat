@echo off
title Regenerating IEEE Section Changes Guide PDF
cd /d "%~dp0"
echo ======================================================================
echo    SELENE : Recompiling Section Changes Guide PDF
echo ======================================================================
echo.
backend\.venv\Scripts\python.exe backend\scripts\generate_changes_guide_pdf.py
pause
