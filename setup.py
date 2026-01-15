import sys
from cx_Freeze import setup, Executable

# Dependencies are automatically detected, but it might need fine tuning.
build_exe_options = {
    "packages": ["PyQt5", "qrcode", "PIL"],
    "excludes": [],
    "include_files": []
}

# GUI applications require a different base on Windows (the default is for a console application).
base = None
if sys.platform == "win32":
    base = "gui"

setup(
    name="QRCodeGenerator",
    version="1.0",
    description="QR Code Generator",
    options={"build_exe": build_exe_options},
    executables=[Executable("main.py", base=base)]
)