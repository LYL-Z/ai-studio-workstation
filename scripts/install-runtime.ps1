$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path "D:\AI-Studio\.cache\uv","D:\AI-Studio\.cache\tmp","D:\AI-Studio\.cache\pip" | Out-Null
$env:UV_CACHE_DIR = "D:\AI-Studio\.cache\uv"
$env:PIP_CACHE_DIR = "D:\AI-Studio\.cache\pip"
$env:TEMP = "D:\AI-Studio\.cache\tmp"
$env:TMP = "D:\AI-Studio\.cache\tmp"
$uv = "C:\Users\Lenovo\AppData\Local\hermes\bin\uv.exe"
$python = "C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe"
& $uv venv --python $python "D:\AI-Studio\runtimes\py312"
& $uv pip install --python "D:\AI-Studio\runtimes\py312\Scripts\python.exe" numpy scipy sympy pandas polars duckdb pillow matplotlib opentimelineio scenedetect
& $uv pip freeze --python "D:\AI-Studio\runtimes\py312\Scripts\python.exe" | Out-File -Encoding utf8 "D:\AI-Studio\runtimes\requirements.lock.txt"
Write-Output "Runtime ready. Caches stayed on D:."
