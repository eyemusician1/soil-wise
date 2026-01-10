# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['SoilWise/main.py'],
    pathex=[],
    binaries=[],
    datas=[
        # SoilWise application assets
        ('SoilWise/assets/images/*', 'SoilWise/assets/images'),
        ('SoilWise/config/*', 'SoilWise/config'),
        
        # Database files
        ('database/*', 'database'),
        
        # Knowledge base data
        ('knowledge_base/*', 'knowledge_base'),
        
        # Data files (includes GeoJSON and other data files)
        ('data/*', 'data'),  # This will include piagapo-zones.geojson
        
        # Map images at root level
        ('piagapo-map.png', '.'),
        
        # Optional: Other UI images at root (if they exist)
        # ('Main UI.png', '.'),
        # ('MAIN UI1.png', '.'),
    ],
    hiddenimports=[
        # PySide6 modules
        'PySide6.QtCore',
        'PySide6.QtGui',
        'PySide6.QtWidgets',
        'PySide6.QtPrintSupport',
        'PySide6.QtCharts',
        
        # Database
        'sqlalchemy',
        'sqlalchemy.ext.declarative',
        'psycopg2',
        'sqlite3',
        
        # Data processing
        'pandas',
        'numpy',
        'geopandas',
        'shapely',
        'shapely.geometry',
        'fiona',
        'pyproj',
        
        # Additional dependencies
        'openpyxl',
        'reportlab',
        'PIL',
        'PIL.Image',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'tkinter',
        'matplotlib',
        'test',
        'unittest',
        'email',
        'http',
        'xmlrpc',
        'pydoc',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='SoilWise',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # Set to True for debugging if needed
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='SoilWise/assets/images/SOILWISE.ico',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='SoilWise',
)
