@echo off
title SELENE Personalized ML Retraining Pipeline
echo ========================================================
echo   SELENE: Continuous Personalization Retraining Pipeline
echo   (Ingesting Sensor Signals and Calibrating Models)
echo ========================================================
echo.

cd /d "%~dp0"
"backend\.venv\Scripts\python.exe" backend\scripts\personalized_retraining_pipeline.py %*

echo.
pause
