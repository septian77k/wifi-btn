from flask import Flask, render_template, request, jsonify, session, redirect, url_for, send_file
import pyautogui
import json
import os
import secrets
import qrcode
import io
import socket
import webbrowser
import threading
import time

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

# File untuk menyimpan konfigurasi titik klik
CONFIG_FILE = 'click_points.json'

# Token autentikasi yang valid
AUTH_TOKEN = secrets.token_urlsafe(32)

# Nonaktifkan failsafe pyautogui
pyautogui.FAILSAFE = False

def get_local_ip():
    """Dapatkan IP address lokal"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def load_points():
    """Load titik-titik klik dari file"""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_points(points):
    """Simpan titik-titik klik ke file"""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(points, f, indent=2)

def is_authenticated():
    """Cek apakah user sudah terautentikasi"""
    return session.get('authenticated') == True

@app.route('/')
def index():
    """Halaman utama untuk HP"""
    if not is_authenticated():
        return redirect(url_for('login'))
    points = load_points()
    return render_template('index.html', points=points)

@app.route('/login')
def login():
    """Halaman login dengan QR code"""
    token = request.args.get('token')
    if token == AUTH_TOKEN:
        session['authenticated'] = True
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/qr')
def show_qr():
    """Halaman untuk menampilkan QR code"""
    local_ip = get_local_ip()
    auth_url = f"http://{local_ip}:5000/login?token={AUTH_TOKEN}"
    return render_template('qr.html', auth_url=auth_url, local_ip=local_ip)

@app.route('/qr-image')
def qr_image():
    """Generate QR code image"""
    local_ip = get_local_ip()
    auth_url = f"http://{local_ip}:5000/login?token={AUTH_TOKEN}"
    
    # Generate QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(auth_url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to bytes
    img_io = io.BytesIO()
    img.save(img_io, 'PNG')
    img_io.seek(0)
    
    return send_file(img_io, mimetype='image/png')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/setup')
def setup():
    """Halaman setup untuk PC"""
    if not is_authenticated():
        return redirect(url_for('login'))
    screen_width, screen_height = pyautogui.size()
    points = load_points()
    return render_template('setup.html', 
                         screen_width=screen_width, 
                         screen_height=screen_height,
                         points=points)

@app.route('/api/screen-size')
def get_screen_size():
    """API untuk mendapatkan ukuran layar"""
    width, height = pyautogui.size()
    return jsonify({'width': width, 'height': height})

@app.route('/api/mouse-position')
def get_mouse_position():
    """API untuk mendapatkan posisi mouse real-time"""
    x, y = pyautogui.position()
    return jsonify({'x': x, 'y': y})

@app.route('/api/points', methods=['GET'])
def get_points():
    """API untuk mendapatkan semua titik"""
    return jsonify(load_points())

@app.route('/api/points', methods=['POST'])
def save_point():
    """API untuk menyimpan titik baru"""
    data = request.json
    points = load_points()
    points[data['name']] = {
        'x': data['x'],
        'y': data['y']
    }
    save_points(points)
    return jsonify({'success': True})

@app.route('/api/points/<path:name>', methods=['DELETE'])
def delete_point(name):
    """API untuk menghapus titik"""
    try:
        points = load_points()
        if name in points:
            del points[name]
            save_points(points)
            print(f"Deleted point: {name}")
            return jsonify({'success': True})
        return jsonify({'success': False, 'message': 'Point not found'}), 404
    except Exception as e:
        print(f"Error deleting point: {str(e)}")
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/click/<path:name>', methods=['POST'])
def click_point(name):
    """API untuk melakukan klik pada titik tertentu"""
    if not is_authenticated():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    try:
        points = load_points()
        if name not in points:
            return jsonify({'success': False, 'message': 'Point not found'}), 404
        
        point = points[name]
        x = int(point['x'])
        y = int(point['y'])
        
        # Log untuk debugging
        print(f"Clicking at: {name} -> ({x}, {y})")
        
        # Lakukan klik
        pyautogui.click(x, y)
        
        return jsonify({
            'success': True, 
            'message': f'Clicked at {name}',
            'x': x,
            'y': y
        })
    except Exception as e:
        print(f"Error clicking: {str(e)}")
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/keyboard/<key>', methods=['POST'])
def press_key(key):
    """API untuk menekan tombol keyboard"""
    if not is_authenticated():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    try:
        # Mapping key yang diizinkan
        allowed_keys = {
            'up': 'up',
            'down': 'down',
            'left': 'left',
            'right': 'right',
            'enter': 'enter',
            'space': 'space',
            'esc': 'esc'
        }
        
        if key not in allowed_keys:
            return jsonify({'success': False, 'message': 'Key not allowed'}), 400
        
        print(f"Pressing key: {key}")
        pyautogui.press(allowed_keys[key])
        
        return jsonify({'success': True, 'message': f'Pressed {key}'})
    except Exception as e:
        print(f"Error pressing key: {str(e)}")
        return jsonify({'success': False, 'message': str(e)}), 500

def open_browser():
    """Buka browser setelah server siap"""
    time.sleep(1.5)  # Tunggu server siap
    webbrowser.open('http://localhost:5000/qr')

if __name__ == '__main__':
    # Tampilkan info saat server start
    local_ip = get_local_ip()
    print("\n" + "="*60)
    print("🚀 Remote Click Server Started!")
    print("="*60)
    print(f"\n📱 Untuk akses dari HP:")
    print(f"   1. Scan QR code yang muncul di browser")
    print(f"   2. Atau akses manual: http://{local_ip}:5000")
    print(f"\n⚙️  Setup di PC: http://localhost:5000/setup")
    print(f"\n💡 Browser akan otomatis terbuka...")
    print("\n" + "="*60 + "\n")
    
    # Buka browser di thread terpisah
    threading.Thread(target=open_browser, daemon=True).start()
    
    # Jalankan server di semua interface agar bisa diakses dari HP
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
