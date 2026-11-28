@echo off
REM Abre la interfaz. La primera vez prepara todo solo (entorno + dependencias)
REM y en cada apertura actualiza yt-dlp, porque YouTube cambia seguido.
setlocal
cd /d "%~dp0"

set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY (
    echo No se encontro Python. Instalalo desde https://www.python.org/downloads/
    echo y marca "Add python.exe to PATH" durante la instalacion.
    pause
    exit /b 1
)

%PY% -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)"
if errorlevel 1 (
    echo Se necesita Python 3.11 o superior. Descargalo de https://www.python.org/downloads/
    pause
    exit /b 1
)

if not exist "venv\Scripts\python.exe" (
    echo Preparando el programa por primera vez, puede tardar un minuto...
    %PY% -m venv venv
    if errorlevel 1 ( echo No se pudo crear el entorno. & pause & exit /b 1 )
)

echo Buscando actualizaciones...
"venv\Scripts\python.exe" -m pip install -q --upgrade -r requirements.txt
if errorlevel 1 (
    echo No se pudieron instalar/actualizar las dependencias. Revisa tu conexion a internet.
    if not exist "venv\Lib\site-packages\yt_dlp" ( pause & exit /b 1 )
)

start "" "venv\Scripts\pythonw.exe" interfaz.py
