from flask import Flask, render_template, request, jsonify, redirect, url_for, send_from_directory, session
import numpy as np
import pandas as pd
from lvq import LVQ
from sklearn.preprocessing import LabelEncoder
import os
from werkzeug.utils import secure_filename
import cv2
from extract_features import extract_features
from PIL import Image
from utils import test_image_variations, test_image_variations_auto, get_class_mapping

#Inisialisasi aplikasi Flask
app = Flask(__name__)
app.secret_key = 'pisalab_secret_key_2025'  # Secret key untuk session

# Konfigurasi upload file / untuk menentukan folder penyimpanan gambar
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load model dan label encoder (Untuk menyediakan variabel global untuk model LVQ dan encoder label)
model = None
label_encoder = None

# Cek Validitas File (Untuk memastikan file yang diunggah memiliki ekstensi yang diperbolehkan)
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Load Model LVQ dan Training (Untuk membca dataset dari fitur_dataset.csv, Mengencode label ke bentuk numerik, dan Membuat objek model LVQ dan melatihnya)
def load_model():
    global model, label_encoder
    
    # Load dataset untuk mendapatkan label
    df = pd.read_csv('fitur_dataset.csv')
    y = df['label'].values
    
    # Inisialisasi dan fit label encoder
    label_encoder = LabelEncoder()
    label_encoder.fit(y)
    
    # Inisialisasi model
    model = LVQ(learning_rate=0.005, max_iter=500, n_prototypes=30)
    
    # Load data training
    X = df.drop('label', axis=1).values
    y_encoded = label_encoder.transform(y)
    
    # Train model
    model.fit(X, y_encoded, n_classes=len(label_encoder.classes_))


def contains_face(image_path):
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    img = cv2.imread(image_path)
    if img is None:
        return False
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    return len(faces) > 0

def has_valid_colors(image_path):
    # Baca gambar menggunakan OpenCV
    img = cv2.imread(image_path)
    if img is None:
        return False
    
# Beranda
@app.route('/')
def home():
    return render_template('index.html', page='beranda')

# Halaman Identifikasi
@app.route('/identifikasi', methods=['GET', 'POST'])
def identifikasi():
    if request.method == 'POST':
        if 'file' not in request.files or request.files['file'].filename == '':
            return render_template('identifikasi.html', page='identifikasi', error='Silakan upload gambar daun pohon pisang!')
        file = request.files['file']
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
        
            try:
                # Pastikan gambar hasil upload selalu RGB
                img = Image.open(filepath)
                if img.mode == 'RGBA':
                    img = img.convert('RGB')
                    img.save(filepath)
                features = extract_features(filepath)
                prediction = model.predict(np.array([features]))
                predicted_class = label_encoder.inverse_transform(prediction)[0]
                disease_info = {
                            'black_sigatoka': {
                                'name': 'Black Sigatoka',
                                'description': 'Penyakit Black Sigatoka (disebut juga Black Leaf Streak Disease) adalah penyakit jamur yang menyerang daun pisang, disebabkan oleh Pseudocercospora Fijiensis. Gejala dari penyakit ini, yaitu Bercak kecil memanjang berwarna kuning pada daun muda, Bercak berkembang menjadi garis-garis hitam dengan pusat nekrotik (mati), dan Daun mengering prematur, mengurangi kemampuan fotosintesis dan hasil buah.',
                                'solution': [
                                    'Pemotongan daun yang menunjukkan gejala penyakit',
                                    'Membakar daun-daun yang sakit untuk memutus sumber infeksi pada bagian inangnya',
                                    'Penggunaan fungisida berbahan aktif'
                                 ],
                                 'prevention': ['Menjaga kesuburan tanah dengan pemupukan yang baik', 'Pemupukan optimal untuk meningkatkan benih tanaman agar lebih tahan terhadap penyakit', 'Memperlebar jarak tanam di daerah endemik', 'Sanitasi kebun agar tidak terlalu lembab']
                             },
                            'healthy_leaf': {
                                'name': 'Daun Sehat',
                                'description': 'Daun dalam kondisi sehat dan normal',
                                'solution': ['Pertahankan perawatan rutin dan pemantauan berkala terhadap gejala penyakit.'],
                                'prevention': ['Pastikan drainase tanah baik', 'Berikan nutrisi yang cukup secara teratur', 'Hindari luka pada tanaman', 'Bersihkan gulma di sekitar tanaman']
                            },
                            'moko_disease': {
                                'name': 'Penyakit Moko',
                                'description': 'Penyakit Moko (disebut juga Blood Disease Bacterium atau BDB) adalah penyakit bakteri yang menyerang tanaman pisang, disebabkan oleh bakteri Ralstonia solanacearum (phylotype IV). Gejala dari penyakit ini, yaitu Daun muda menguning, layu, dan menggantung, Bagian dalam batang dan bonggol membusuk, berwarna cokelat kehitaman, dan mengeluarkan bau tidak sedap, Buah pisang mengering, berwarna kecokelatan, dan tidak berkembang sempurna, dan Jika dipotong, batang atau buah mengeluarkan lendir bakteri berwarna putih atau kekuningan.',
                                'solution': [
                                    'Lakukan pengasapan pada tanaman yang terserang sebelum pemusnahan',
                                    'Identifikasi dan isolasi lokasi yang sudah terkena penyakit',
                                    'Sanitasi area yang terdampak',
                                    'Pemotongan bunga jantan pada tanaman terserang bila belum parah'
                                ],
                                'prevention': ['Penggunaan varietas pisang yang tahan', 'Menanam bibit sehat, tidak membawa bibit dari daerah terinfeksi', 'Pemberian pupuk organik', 'Pengapuran atau peberian abu untuk meningkatkan pH & kondisi tanah','Perbaikan drainase']
                            },
                            'panama_disease': {
                                'name': 'Penyakit Panama',
                                'description': 'Penyakit Panama (disebut juga Fusarium Wilt) adalah penyakit jamur tanah yang disebabkan oleh Fusarium Oxysporum f. sp. Cubense (FOC). Gejala dari penyakit ini, yaitu Daun layu dimulai dari daun tua, Pembuluh xilem pada bonggol berwarna cokelat atau merah, dan Tanaman mati secara progresif tanpa pemulihan.',
                                'solution': [
                                    'Membakar tanaman yang sakit untuk mencegah penyebaran',
                                    'Injeksi tanaman yang sakit dengan herbisida atau minyak tanah sehingga tanaman mati',
                                    'Pemusnahan pisang liar saat pembukaan kebun agar tidak jadi sumber serangan'
                                ],
                                'prevention': ['Gunakan varietas yang tahan', 'Gunakan bibit pisang yang bebas Fusarium', 'Pemupukan yang cukup', 'Disinfeksi alat pertanian sebelum digunakan']
                            },
                            'yellow_sigatoka': {
                                'name': 'Yellow Sigatoka',
                                'description': 'Penyakit Yellow Sigatoka adalah penyakit jamur yang disebabkan oleh Pseudocercospora Musae. Gejala dari penyakit ini, yaitu Bercak kuning pucat pada daun, berbentuk oval atau elips, Bercak berubah menjadi cokelat dengan tepi kuning, dan Tidak seagresif Black Sigatoka, tetapi tetap mengurangi produktivitas.',
                                'solution': [ 
                                    'Pemotongan daun yang menunjukkan gejala penyakit',
                                    'Membakar daun-daun yang sakit untuk memutus sumber infeksi pada bagian inangnya',
                                    'Penggunaan fungisida berbahan aktif'
                                ],
                                'prevention': ['Menjaga kesuburan tanah dengan pemupukan yang baik', 'Pemupukan optimal untuk meningkatkan benih tanaman agar lebih tahan terhadap penyakit', 'Memperlebar jarak tanam di daerah endemik', 'Sanitasi kebun agar tidak terlalu lembab']
                            }
                }
                
                return render_template('hasil.html', image_path=f'/static/uploads/{filename}', disease_info=disease_info[predicted_class], page='identifikasi')
            except Exception as e:
                return render_template('identifikasi.html', page='identifikasi', error=f'Terjadi kesalahan: {str(e)}')
        else:
            return render_template('identifikasi.html', page='identifikasi', error='Format file tidak didukung!')
    return render_template('identifikasi.html', page='identifikasi')

# Halaman Tentang dan Kontak
@app.route('/tentang')
def tentang():
    return render_template('tentang.html', page='tentang')

@app.route('/kontak')
def kontak():
    return render_template('kontak.html', page='kontak')

@app.route('/static/test_variations/<filename>')
def serve_variation_image(filename):
    """Serve variation images from test_variations folder"""
    return send_from_directory('static/test_variations', filename)

@app.route('/pengujian', methods=['GET', 'POST'])
def pengujian():
    if request.method == 'POST':
        if 'file' not in request.files or request.files['file'].filename == '':
            return render_template('pengujian.html', page='pengujian', error='Silakan upload gambar daun pohon pisang!')
        
        file = request.files['file']
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                # Pastikan gambar hasil upload selalu RGB
                img = Image.open(filepath)
                if img.mode == 'RGBA':
                    img = img.convert('RGB')
                    img.save(filepath)
                
                # Lakukan pengujian otomatis dengan 5 variasi
                test_results = test_image_variations_auto(filepath, model, label_encoder)
                
                if test_results:
                    # Simpan hasil pengujian dalam session untuk akses di halaman perbandingan
                    session['last_test_results'] = {
                        'test_results': test_results,
                        'original_image': f'/static/uploads/{filename}'
                    }
                    return render_template('hasil_pengujian_auto.html', 
                                         test_results=test_results, 
                                         original_image=f'/static/uploads/{filename}',
                                         page='pengujian')
                else:
                    return render_template('pengujian.html', page='pengujian', error='Gagal membuat variasi gambar!')
                    
            except Exception as e:
                return render_template('pengujian.html', page='pengujian', error=f'Terjadi kesalahan: {str(e)}')
        else:
            return render_template('pengujian.html', page='pengujian', error='Format file tidak didukung!')
    
    return render_template('pengujian_auto.html', page='pengujian')

@app.route('/perbandingan')
def perbandingan():
    """Halaman perbandingan visual variasi gambar"""
    if 'last_test_results' in session:
        return render_template('perbandingan_variasi.html', 
                             test_results=session['last_test_results']['test_results'],
                             original_image=session['last_test_results']['original_image'],
                             page='pengujian')
    else:
        return redirect('/pengujian')

# Run aplikasi
if __name__ == '__main__':
    # Buat folder uploads jika belum ada
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    # Load model saat aplikasi dimulai
    load_model()
    
    # Jalankan aplikasi
    app.run(debug=True)
