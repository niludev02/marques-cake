@echo off
cd /d "%~dp0"

if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
) else (
    echo [ERRO] Ambiente virtual ".venv" nao encontrado.
    pause
    exit /b 1
)

python manage.py migrate
if errorlevel 1 (
    echo [ERRO] Falha ao preparar o banco de dados.
    pause
    exit /b 1
)

start "" "http://127.0.0.1:8000/"
python manage.py runserver 127.0.0.1:8000
