@echo off
echo ========================================
echo SUBIENDO DASHBOARD A GITHUB
echo ========================================

cd /d "c:\Users\LP7\Documents\pyton\templates"
echo Directorio actual: %CD%

echo.
echo [1/8] Verificando Git...
git --version

echo.
echo [2/8] Estado del repositorio...
git status

echo.
echo [3/8] Inicializando repositorio...
git init

echo.
echo [4/8] Removiendo remote anterior...
git remote remove origin

echo.
echo [5/8] Agregando repositorio remoto...
git remote add origin https://github.com/luispaivav-byte/Master-of-Management-.git

echo.
echo [6/8] Agregando archivos...
git add .

echo.
echo [7/8] Haciendo commit...
git commit -m "Dashboard Obras de Arte v1.0 - Aplicacion completa"

echo.
echo [8/8] Subiendo a GitHub...
git push -u origin main

echo.
echo ========================================
echo PROCESO COMPLETADO
echo Verifica: https://github.com/luispaivav-byte/Master-of-Management-
echo ========================================
pause
