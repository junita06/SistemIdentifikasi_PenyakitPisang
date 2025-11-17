# 🤖 Fitur Pengujian Otomatis - PisaLab.id

## Deskripsi
Fitur pengujian otomatis memungkinkan sistem untuk secara otomatis menentukan kelas terbaik untuk gambar daun pisang berdasarkan analisis 5 variasi kondisi gambar yang berbeda.

## Fitur Utama

### 1. **Prediksi Otomatis**
- Sistem tidak memerlukan input kelas yang diharapkan
- Otomatis menganalisis dan menentukan kelas terbaik
- Berdasarkan konsistensi prediksi dari 5 variasi gambar

### 2. **5 Variasi Gambar**
1. **Asli** - Gambar tanpa modifikasi
2. **Pencahayaan** - Gambar dengan pencahayaan redup (60% brightness)
3. **Sudut miring** - Gambar yang dirotasi 15 derajat
4. **Blur ringan** - Gambar dengan efek blur Gaussian (radius 1.5)
5. **Kontras tinggi** - Gambar dengan kontras ditingkatkan 80%

### 3. **Analisis Konsistensi**
- Menghitung distribusi prediksi untuk setiap kelas
- Menentukan kelas dominan (paling sering diprediksi)
- Menghitung persentase konsistensi prediksi

### 4. **Tampilan Hasil Lengkap**
- Kelas dominan yang terdeteksi
- Persentase konsistensi prediksi
- Distribusi prediksi untuk semua kelas
- Tabel detail hasil pengujian

## Cara Menggunakan

### 1. Melalui Web Interface
1. Buka aplikasi di browser: `http://localhost:5000`
2. Klik menu "Pengujian" di navigasi
3. Upload gambar daun pisang
4. Klik "Mulai Analisis Otomatis"
5. Lihat hasil analisis otomatis

### 2. Melalui Command Line
```bash
# Test dengan script contoh
python contoh_pengujian_auto.py "path/to/image.jpg"
```

## Format Output

### Tabel Hasil
```
| No | Nama File        | Suasana      | Prediksi |
| -- | ---------------- | ------------ | -------- |
| 1  | moko_asli.jpg    | Asli         | Moko     |
| 2  | moko_redup.jpg   | Pencahayaan  | Moko     |
| 3  | moko_miring.jpg  | Sudut miring | Panama   |
| 4  | moko_blur.jpg    | Blur ringan  | Moko     |
| 5  | moko_kontras.jpg | Kontras tinggi| Moko    |
```

### Informasi Analisis
- **Kelas Dominan**: Moko (3 dari 5 prediksi)
- **Konsistensi**: 60.0% (3 dari 5 prediksi konsisten)
- **Distribusi**: Moko (3), Panama (2)

## Interpretasi Hasil

### Konsistensi Tinggi (80-100%)
- Model sangat yakin dengan prediksinya
- Gambar memiliki karakteristik yang jelas
- Kelas dominan dapat dipercaya

### Konsistensi Sedang (60-79%)
- Model cukup yakin dengan prediksinya
- Ada sedikit variasi dalam prediksi
- Kelas dominan masih dapat dipercaya

### Konsistensi Rendah (<60%)
- Model kurang yakin dengan prediksinya
- Banyak variasi dalam prediksi
- Perlu analisis lebih lanjut

## Keunggulan Sistem Otomatis

### 1. **Kemudahan Penggunaan**
- Tidak perlu pengetahuan tentang kelas penyakit
- Cukup upload gambar dan lihat hasil
- Cocok untuk pengguna awam

### 2. **Analisis Komprehensif**
- Menguji ketahanan model di berbagai kondisi
- Memberikan gambaran lengkap tentang prediksi
- Menunjukkan tingkat kepercayaan model

### 3. **Efisiensi**
- Otomatis menentukan kelas terbaik
- Menghemat waktu dalam analisis
- Hasil yang objektif

## File yang Ditambahkan

### File Baru
- `templates/pengujian_auto.html` - Halaman form pengujian otomatis
- `templates/hasil_pengujian_auto.html` - Halaman hasil pengujian otomatis
- `contoh_pengujian_auto.py` - Script contoh pengujian otomatis

### File yang Dimodifikasi
- `utils.py` - Menambahkan fungsi `test_image_variations_auto()`
- `app.py` - Mengubah route pengujian untuk otomatis

## Contoh Penggunaan

### Web Interface
1. Upload gambar daun pisang
2. Sistem otomatis membuat 5 variasi
3. Menganalisis prediksi untuk setiap variasi
4. Menampilkan kelas dominan dan konsistensi

### Command Line
```bash
python contoh_pengujian_auto.py dataset/moko_disease/Moko Disease (1).jpg
```

Output:
```
Testing gambar: dataset/moko_disease/Moko Disease (1).jpg
============================================================
Kelas Dominan: Moko
Konsistensi: 80.0%
Prediksi konsisten: 4 dari 5

📊 Distribusi Prediksi:
  Moko: 4 prediksi
  Panama: 1 prediksi

| No | Nama File        | Suasana      | Prediksi |
| -- | ---------------- | ------------ | -------- |
|  1 | moko_asli.jpg    | Asli         | Moko     |
|  2 | moko_redup.jpg   | Pencahayaan  | Moko     |
|  3 | moko_miring.jpg  | Sudut miring | Panama   |
|  4 | moko_blur.jpg    | Blur ringan  | Moko     |
|  5 | moko_kontras.jpg | Kontras tinggi| Moko    |

Analisis Detail:
  Asli: Moko
  Pencahayaan: Moko
  Sudut miring: Panama
  Blur ringan: Moko
  Kontras tinggi: Moko
```

## Manfaat untuk Pengguna

### 1. **Kemudahan**
- Tidak perlu memilih kelas
- Proses yang lebih sederhana
- Hasil yang mudah dipahami

### 2. **Keandalan**
- Analisis berdasarkan multiple variasi
- Konsistensi sebagai indikator kepercayaan
- Distribusi prediksi yang transparan

### 3. **Efisiensi**
- Otomatis menentukan kelas terbaik
- Menghemat waktu analisis
- Hasil yang objektif dan konsisten

## Troubleshooting

### Error "Gagal membuat variasi gambar"
- Pastikan gambar valid (JPG/PNG)
- Cek folder `static/test_variations/` ada
- Pastikan ada ruang disk yang cukup

### Konsistensi rendah
- Coba dengan gambar yang lebih jelas
- Pastikan gambar adalah daun pisang
- Coba gambar dari sudut yang berbeda

### Prediksi tidak konsisten
- Ini normal untuk gambar yang ambigu
- Lihat distribusi untuk analisis lebih lanjut
- Konsultasikan dengan ahli jika diperlukan 