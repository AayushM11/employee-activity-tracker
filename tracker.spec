# -*- mode: python ; coding: utf-8 -*-
# Build:  pyinstaller tracker.spec --clean
# Output: dist/DesktopActivityTracker.exe

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=['.'],
    binaries=[],
    datas=[('.env.example', '.')],
    hiddenimports=[
        'win32gui', 'win32process', 'win32con', 'win32api',
        'psutil', 'pydantic', 'dotenv',
        'sqlite3', 'tkinter', 'tkinter.ttk',
        'tkinter.scrolledtext', 'tkinter.messagebox',
    ],
    hookspath=[],
    runtime_hooks=[],
    excludes=['matplotlib', 'numpy', 'PIL'],
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='DesktopActivityTracker',
    debug=False,
    strip=False,
    upx=True,
    console=False,          # GUI only — no console window
    icon=None,              # replace with 'assets/icon.ico' if desired
)
