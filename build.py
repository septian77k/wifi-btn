"""
Script untuk build aplikasi menjadi executable Windows
Jalankan: python build.py
"""
import PyInstaller.__main__
import os
import shutil

# Nama aplikasi
APP_NAME = "RemoteClick"

# Hapus folder build lama jika ada
if os.path.exists('build'):
    shutil.rmtree('build')
if os.path.exists('dist'):
    shutil.rmtree('dist')

print("🔨 Building Remote Click...")
print("=" * 60)

# Build dengan PyInstaller
PyInstaller.__main__.run([
    'server.py',
    '--name=' + APP_NAME,
    '--onefile',
    '--windowed',
    '--icon=NONE',
    '--add-data=templates;templates',
    '--hidden-import=flask',
    '--hidden-import=pyautogui',
    '--hidden-import=qrcode',
    '--hidden-import=PIL',
    '--collect-all=flask',
    '--collect-all=qrcode',
    '--noconfirm',
])

print("\n" + "=" * 60)
print(f"✅ Build selesai!")
print(f"📁 File executable ada di: dist/{APP_NAME}.exe")
print(f"\n💡 Cara menggunakan:")
print(f"   1. Double-click {APP_NAME}.exe")
print(f"   2. Browser akan otomatis terbuka dengan QR code")
print(f"   3. Scan QR code dari HP")
print("=" * 60)
