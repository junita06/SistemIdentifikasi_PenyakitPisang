# 🚀 Panduan Cepat Fitur Pengujian Akurasi

## Cara Menggunakan

### 1. Melalui Web Interface
1. Buka aplikasi di browser: `http://localhost:5000`
2. Klik menu "Pengujian" di navigasi
3. Upload gambar daun pisang
4. Pilih kelas yang diharapkan dari dropdown
5. Klik "Mulai Pengujian"
6. Lihat hasil dalam format tabel

### 2. Melalui Command Line
```bash
# Test dengan script contoh
python contoh_pengujian.py "path/to/image.jpg" "moko_disease"

# Bersihkan file lama
python cleanup_variations.py --max-age 24
```

## Kelas yang Tersedia
- `black_sigatoka` → Black Sigatoka
- `healthy_leaf` → Daun Sehat  
- `moko_disease` → Moko
- `panama_disease` → Panama
- `yellow_sigatoka` → Yellow Sigatoka

## 5 Variasi yang Dibuat
1. **Asli** - Gambar tanpa modifikasi
2. **Pencahayaan** - Brightness 60%
3. **Sudut miring** - Rotasi 15°
4. **Blur ringan** - Gaussian blur radius 1.5
5. **Kontras tinggi** - Contrast +80%

## Format Output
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

## Troubleshooting

### Error "Gagal membuat variasi gambar"
- Pastikan gambar valid (JPG/PNG)
- Cek folder `static/test_variations/` ada

### Error "Format file tidak didukung"  
- Upload file JPG, PNG, atau JPEG
- Pastikan file tidak rusak

### Prediksi selalu salah
- Pilih kelas yang sesuai dengan gambar
- Gunakan gambar daun pisang yang jelas
- Coba gambar yang berbeda

## Maintenance
```bash
# Bersihkan file lama (lebih dari 24 jam)
python cleanup_variations.py

# Lihat file yang akan dihapus (dry run)
python cleanup_variations.py --dry-run

# Bersihkan file lebih dari 12 jam
python cleanup_variations.py --max-age 12
``` 