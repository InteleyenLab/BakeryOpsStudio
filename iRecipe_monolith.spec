# -*- mode: python ; coding: utf-8 -*-

import os
block_cipher = None

# Lista de archivos y carpetas a incluir
added_files = [
    ('recetas.db', '.'),                    # Base de datos
    ('config.py', '.'),                     # Configuración
    ('README.md', '.'),                     # Documentación
    ('docs/manual.html', 'docs/'),          # Manual de usuario
    ('ui/*.py', 'ui/'),                     # Archivos UI
    ('models/*.py', 'models/'),             # Modelos
    ('data/*.py', 'data/'),                 # Capa de datos
    ('utils/*.py', 'utils/')                # Utilidades
]

a = Analysis(
    ['main.py'],
    pathex=['e:\\CODE\\HomeLab\\Desarrollos\\COSTOS'],
    binaries=[],
    datas=added_files,
    hiddenimports=[
        'pandas', 
        'openpyxl',
        'reportlab',
        'reportlab.platypus',
        'reportlab.lib',
        'reportlab.lib.styles',
        'reportlab.lib.pagesizes',
        'sqlite3',
        'PyQt5',
        'PyQt5.QtWidgets',
        'PyQt5.QtCore',
        'PyQt5.QtGui'
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(
    a.pure, 
    a.zipped_data,
    cipher=block_cipher
)

# Configurar el EXE como un único archivo
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,       # Incluir binarios en el EXE
    a.zipfiles,       # Incluir archivos ZIP en el EXE
    a.datas,          # Incluir datos en el EXE
    [],
    name='iRecipe',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,  # None asegura que sea completamente portable
    console=False,        # Sin ventana de consola
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='docs\\favicon.ico' if os.path.exists('docs\\favicon.ico') else None
)