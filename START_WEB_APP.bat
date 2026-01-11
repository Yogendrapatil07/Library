@echo off
echo ============================================
echo   LIBRARY AUTOMATION SYSTEM - WEB VERSION
echo ============================================
echo.
echo Starting the web application...
echo.
timeout /t 2 /nobreak >nul
start http://localhost:5000
echo.
echo Browser should open automatically!
echo.
echo If not, manually open: http://localhost:5000
echo.
echo Login: admin / admin123
echo.
echo ============================================
pause
