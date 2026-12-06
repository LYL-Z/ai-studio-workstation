@echo off
pwsh -NoProfile -File "D:\AI-Studio\scripts\studio-task.ps1" %*
exit /b %ERRORLEVEL%
