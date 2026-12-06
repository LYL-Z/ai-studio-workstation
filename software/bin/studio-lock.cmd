@echo off
pwsh -NoProfile -File "D:\AI-Studio\scripts\studio-lock.ps1" %*
exit /b %ERRORLEVEL%
