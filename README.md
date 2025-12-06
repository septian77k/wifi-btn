# Remote Click - Kontrol Klik PC dari HP

Project sederhana untuk mengontrol klik mouse di PC dari HP melalui WiFi/Hotspot.

## Fitur
- Setup titik-titik klik di layar PC
- Kontrol dari HP dengan tombol yang sudah diset
- Koneksi melalui WiFi/Hotspot lokal
- Autentikasi dengan QR code (scan sekali, langsung masuk)
- Interface web yang responsif

## Instalasi

### Opsi 1: Jalankan Langsung (Recommended)
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Double-click file `RemoteClick.vbs` (tanpa console window)
   Atau double-click `RemoteClick.bat` (dengan console window)

### Opsi 2: Build ke Executable
1. Install dependencies termasuk PyInstaller:
```bash
pip install -r requirements.txt
```

2. Build executable:
```bash
python build.py
```

3. File `RemoteClick.exe` akan ada di folder `dist/`
4. Double-click `RemoteClick.exe` untuk menjalankan

### Opsi 3: Manual dari Command Line
```bash
python server.py
```

## Cara Menggunakan

### 1. Jalankan Server di PC
- **Cara Mudah**: Double-click `RemoteClick.vbs` atau `RemoteClick.bat`
- **Manual**: Jalankan `python server.py`

Browser akan otomatis terbuka menampilkan QR code.

### 2. Lihat QR Code (di PC)
- QR code otomatis muncul di browser
- Jika tidak muncul, akses: `http://localhost:5000/qr`

### 3. Scan QR Code dari HP
- Pastikan HP dan PC terhubung ke WiFi/Hotspot yang sama
- Buka kamera atau QR scanner di HP
- Scan QR code yang ditampilkan di PC
- Browser akan otomatis terbuka dan Anda langsung masuk
- **Tidak perlu login lagi**, autentikasi tersimpan di session

### 4. Setup Titik Klik (di PC atau HP)
- Akses: `http://localhost:5000/setup`
- Gerakkan mouse ke posisi yang ingin diklik
- Catat koordinat X dan Y
- Masukkan nama tombol dan koordinat
- Klik "Tambah Titik"

### 5. Kontrol dari HP
- Setelah scan QR, Anda sudah bisa langsung menggunakan
- Tekan tombol untuk melakukan klik
- Tidak perlu scan ulang kecuali logout atau clear browser data

## Tips
- Koordinat mouse ditampilkan real-time saat setup
- Titik-titik tersimpan di file `click_points.json`
- Refresh otomatis setiap 5 detik di halaman control
- Pastikan firewall tidak memblokir port 5000

## Troubleshooting

**HP tidak bisa akses server:**
- Pastikan PC dan HP di jaringan WiFi yang sama
- Cek firewall Windows, izinkan Python atau port 5000
- Coba matikan firewall sementara untuk testing

**Klik tidak akurat:**
- Pastikan koordinat yang dimasukkan benar
- Cek resolusi layar tidak berubah
- Setup ulang titik klik jika perlu

## Teknologi
- Python Flask (web server)
- PyAutoGUI (kontrol mouse)
- HTML/CSS/JavaScript (interface)
