@echo off
pwsh -NoProfile -File "D:\AI-Studio\scripts\doctor.ps1" %*
exit /b %ERRORLEVEL%
