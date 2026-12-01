@echo off
setlocal
chcp 65001 >nul

cd /d "%~dp0"

echo.
echo  Sankofa 360 - build e servidor local
echo  -------------------------------------
echo.

where python >nul 2>nul
if errorlevel 1 (
  echo  Python nao encontrado no PATH.
  echo  Instale o Python 3.13 em https://www.python.org/downloads/
  echo  e marque a opcao "Add python.exe to PATH".
  echo.
  pause
  exit /b 1
)

python -c "import jinja2" >nul 2>nul
if errorlevel 1 (
  echo  Jinja2 nao encontrado.
  echo  Execute: python -m pip install -r requirements.txt
  echo.
  pause
  exit /b 1
)

echo  [1/2] Construindo o site...
python src\build.py
if errorlevel 1 (
  echo.
  echo  O build falhou. Veja as mensagens acima.
  echo.
  pause
  exit /b 1
)

echo.
echo  [2/2] Servindo em http://127.0.0.1:8765/
echo  Feche esta janela ou pressione Ctrl+C para encerrar.
echo.

start "" http://127.0.0.1:8765/
python -m http.server 8765 --bind 127.0.0.1 --directory dist

endlocal
