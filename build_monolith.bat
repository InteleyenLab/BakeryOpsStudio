@echo off
echo Limpiando directorios anteriores...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo Instalando dependencias necesarias...
pip install pyinstaller pandas openpyxl reportlab pyqt5

echo Construyendo ejecutable monolítico...
pyinstaller iRecipe_monolith.spec

echo Proceso completado.
if exist dist\iRecipe.exe (
    echo El ejecutable ha sido creado en dist\iRecipe.exe
) else (
    echo Error: No se pudo crear el ejecutable.
)
pause