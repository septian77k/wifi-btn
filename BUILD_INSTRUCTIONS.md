# Cara Build Remote Click menjadi Executable

## Metode 1: Menggunakan File Batch (Paling Mudah)

### Tanpa Console Window (Recommended):
1. Double-click `RemoteClick.vbs`
2. Server akan berjalan di background
3. Browser otomatis terbuka dengan QR code

### Dengan Console Window:
1. Double-click `RemoteClick.bat`
2. Console window akan muncul (bisa lihat log)
3. Browser otomatis terbuka dengan QR code

**Keuntungan:**
- Tidak perlu build
- Langsung jalan
- Mudah di-update (edit server.py langsung)

---

## Metode 2: Build ke Executable (.exe)

### Langkah-langkah:

1. **Install PyInstaller:**
```bash
pip install pyinstaller
```

2. **Jalankan build script:**
```bash
python build.py
```

3. **Hasil build:**
- File `RemoteClick.exe` ada di folder `dist/`
- Ukuran sekitar 20-30 MB
- Bisa dijalankan tanpa Python terinstall

4. **Cara pakai:**
- Double-click `RemoteClick.exe`
- Browser otomatis terbuka
- Scan QR code dari HP

### Build Manual (Alternatif):

Jika build.py tidak bekerja, gunakan command ini:

```bash
pyinstaller --name=RemoteClick --onefile --windowed --add-data="templates;templates" --hidden-import=flask --hidden-import=pyautogui --hidden-import=qrcode --collect-all=flask server.py
```

**Keuntungan:**
- Tidak perlu Python terinstall di PC lain
- Single file executable
- Bisa dibagikan ke orang lain

**Kekurangan:**
- File besar (20-30 MB)
- Proses build agak lama
- Perlu rebuild setiap update

---

## Metode 3: Buat Shortcut Desktop

1. Buat file `RemoteClick.lnk` (shortcut)
2. Target: `C:\Windows\System32\wscript.exe "C:\path\to\RemoteClick.vbs"`
3. Ganti icon jika mau
4. Taruh di desktop

---

## Troubleshooting

### Build gagal:
- Pastikan PyInstaller terinstall: `pip install pyinstaller`
- Coba build manual dengan command di atas
- Cek apakah semua dependencies terinstall

### Executable tidak jalan:
- Coba jalankan dari command prompt untuk lihat error
- Pastikan folder `templates` ada di folder yang sama dengan .exe
- Atau gunakan metode batch file saja (lebih reliable)

### Browser tidak otomatis terbuka:
- Buka manual: `http://localhost:5000/qr`
- Cek apakah port 5000 sudah dipakai aplikasi lain

---

## Rekomendasi

**Untuk penggunaan pribadi:** Gunakan `RemoteClick.vbs` (paling mudah)

**Untuk dibagikan ke orang lain:** Build ke .exe dengan `python build.py`

**Untuk development:** Jalankan `python server.py` langsung
