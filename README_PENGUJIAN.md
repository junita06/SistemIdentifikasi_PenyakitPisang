# Fitur Pengujian Akurasi - PisaLab.id

## Deskripsi
Fitur pengujian akurasi memungkinkan pengguna untuk menguji ketahanan model LVQ dalam mengidentifikasi penyakit daun pisang dengan berbagai kondisi gambar yang berbeda.

## Fitur Utama

### 1. Pengujian dengan 5 Variasi Gambar
Sistem akan secara otomatis membuat 5 variasi dari gambar yang diupload:

1. **Asli** - Gambar tanpa modifikasi
2. **Pencahayaan** - Gambar dengan pencahayaan redup (60% brightness)
3. **Sudut miring** - Gambar yang dirotasi 15 derajat
4. **Blur ringan** - Gambar dengan efek blur Gaussian (radius 1.5)
5. **Kontras tinggi** - Gambar dengan kontras ditingkatkan 80%

### 2. Tabel Hasil Pengujian
Hasil ditampilkan dalam format tabel yang rapi dengan kolom:
- **No** - Nomor urut
- **Nama File** - Nama file variasi gambar
- **Suasana** - Jenis modifikasi yang diterapkan
- **Prediksi** - Hasil prediksi model
- **Hasil** - Indikator benar (✔️) atau salah (❌)

### 3. Perhitungan Akurasi
Sistem menghitung akurasi keseluruhan berdasarkan:
- Jumlah prediksi benar dari total 5 variasi
- Persentase akurasi yang ditampilkan dengan format desimal

## Cara Menggunakan

### 1. Akses Halaman Pengujian
- Klik menu "Pengujian" di navigasi utama
- Atau akses langsung ke `/pengujian`

### 2. Upload Gambar
- Klik area upload atau drag & drop gambar
- Format yang didukung: JPG, PNG, JPEG
- Pastikan gambar adalah daun pisang yang jelas

### 3. Pilih Kelas Diharapkan
- Pilih kelas yang seharusnya diprediksi dari dropdown:
  - Black Sigatoka
  - Daun Sehat
  - Moko
  - Panama
  - Yellow Sigatoka

### 4. Jalankan Pengujian
- Klik tombol "Mulai Pengujian"
- Sistem akan memproses dan menampilkan hasil

## Hasil Pengujian

### Tampilan Hasil
1. **Gambar Asli** - Ditampilkan di bagian atas
2. **Kelas Diharapkan** - Label kelas yang dipilih
3. **Akurasi Keseluruhan** - Persentase dan jumlah prediksi benar
4. **Grid Variasi** - Ringkasan visual untuk setiap variasi
5. **Tabel Detail** - Tabel lengkap dengan semua informasi

### Interpretasi Hasil
- **Akurasi 100%** - Model sangat robust terhadap variasi
- **Akurasi 80%** - Model cukup baik dengan sedikit kesalahan
- **Akurasi < 60%** - Model perlu perbaikan untuk kondisi tertentu

## File yang Ditambahkan/Dimodifikasi

### File Baru
- `utils.py` - Fungsi utilitas untuk variasi gambar dan pengujian
- `templates/pengujian.html` - Halaman form pengujian
- `templates/hasil_pengujian.html` - Halaman hasil pengujian

### File yang Dimodifikasi
- `app.py` - Menambahkan route `/pengujian`
- `templates/base.html` - Menambahkan menu navigasi "Pengujian"

### Direktori Baru
- `static/test_variations/` - Menyimpan variasi gambar sementara

## Dependencies Tambahan
Fitur ini menggunakan library tambahan:
- `PIL.ImageEnhance` - Untuk modifikasi brightness dan contrast
- `PIL.ImageFilter` - Untuk efek blur
- `cv2` - Untuk operasi gambar dasar

## Contoh Output

```
| No | Nama File        | Suasana      | Prediksi | Hasil |
| -- | ---------------- | ------------ | -------- | ----- |
| 1  | moko_asli.jpg    | Asli         | Moko     | ✔️    |
| 2  | moko_redup.jpg   | Pencahayaan  | Moko     | ✔️    |
| 3  | moko_miring.jpg  | Sudut miring | Panama   | ❌    |
| 4  | moko_blur.jpg    | Blur ringan  | Moko     | ✔️    |
| 5  | moko_kontras.jpg | Kontras tinggi| Moko    | ✔️    |

Akurasi: 80.0% (4 dari 5 prediksi benar)
```

## Catatan Teknis

### Keamanan
- File variasi gambar disimpan sementara di `static/test_variations/`
- Direkomendasikan untuk membersihkan folder ini secara berkala

### Performa
- Proses pengujian memakan waktu sekitar 5-10 detik
- Bergantung pada ukuran dan kompleksitas gambar

### Kompatibilitas
- Mendukung semua browser modern
- Responsive design untuk mobile dan desktop
- Kompatibel dengan Python 3.7+

## Troubleshooting

### Error "Gagal membuat variasi gambar"
- Pastikan gambar yang diupload valid
- Cek format file (JPG, PNG, JPEG)
- Pastikan folder `static/test_variations/` ada dan dapat ditulis

### Error "Format file tidak didukung"
- Upload file dengan ekstensi yang benar
- Pastikan file tidak rusak

### Prediksi selalu salah
- Periksa apakah kelas yang dipilih sesuai dengan gambar
- Pastikan gambar daun pisang jelas dan tidak blur
- Coba dengan gambar yang berbeda 