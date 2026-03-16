@echo off
title Gerando executavel - Calculadora de Markup
color 0A

echo.
echo  ==========================================
echo   Calculadora de Markup  -  Build Script
echo  ==========================================
echo.

:: Verifica Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERRO] Python nao encontrado.
    echo  Instale em: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo  [1/4] Instalando customtkinter...
pip install customtkinter --quiet --upgrade
if errorlevel 1 (
    echo  [ERRO] Falha ao instalar customtkinter.
    pause
    exit /b 1
)

echo  [2/4] Instalando PyInstaller...
pip install pyinstaller --quiet --upgrade
if errorlevel 1 (
    echo  [ERRO] Falha ao instalar PyInstaller.
    pause
    exit /b 1
)

echo  [3/4] Gerando executavel (pode demorar 1-2 minutos)...
pyinstaller ^
    --onefile ^
    --windowed ^
    --name "Calculadora Markup" ^
    --collect-all customtkinter ^
    calculator_gui.py

if errorlevel 1 (
    echo  [ERRO] Falha ao gerar o executavel.
    pause
    exit /b 1
)

echo  [4/4] Limpando arquivos temporarios...
rmdir /s /q build 2>nul
del /f /q "Calculadora Markup.spec" 2>nul

echo.
echo  ==========================================
echo   CONCLUIDO!
echo.
echo   Arquivo gerado:
echo   dist\Calculadora Markup.exe
echo.
echo   Basta copiar esse .exe para qualquer
echo   computador com Windows - sem instalar
echo   Python ou qualquer outra dependencia.
echo  ==========================================
echo.
pause
