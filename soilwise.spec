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
        
        # CRITICAL: Map and GeoJSON files at root level for easy access
        ('piagapo-map.png', '.'),
        ('data/piagapo-zones.geojson', '.'),
        
        # Other data files
        ('data/*', 'data'),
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
        # ✅ NEW: Additional exclusions for faster startup
        'IPython',
        'notebook',
        'jupyter',
        'sphinx',
        'pytest',
        'setuptools',
        'distutils',
        'pip',
        'wheel',
        'pkg_resources',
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
    upx=False,  # ✅ CHANGED: Disabled UPX for 30-50% faster startup
    console=False,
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
    upx=False,  # ✅ CHANGED: Disabled UPX here too
    upx_exclude=[],
    name='SoilWise',
)