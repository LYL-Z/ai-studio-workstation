$ErrorActionPreference = "Stop"
$env:TEMP = "D:\AI-Studio\.cache\tmp"
$env:TMP = "D:\AI-Studio\.cache\tmp"
& "C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe" "D:\AI-Studio\studio.py" diagnose
exit $LASTEXITCODE
