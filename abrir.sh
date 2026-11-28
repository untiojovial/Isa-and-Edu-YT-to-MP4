#!/usr/bin/env bash
# macOS/Linux: prepara el entorno la primera vez, actualiza yt-dlp y abre la interfaz.
set -e
cd "$(dirname "$0")"
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' \
  || { echo "Se necesita Python 3.11 o superior."; exit 1; }
[ -d venv ] || python3 -m venv venv
venv/bin/python -m pip install -q --upgrade -r requirements.txt
exec venv/bin/python interfaz.py
