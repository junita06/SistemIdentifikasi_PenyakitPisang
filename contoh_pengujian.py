#!/usr/bin/env python3
"""
Contoh penggunaan fitur pengujian akurasi
Script ini menunjukkan bagaimana menggunakan fungsi pengujian secara programatik
"""

import os
import sys
from utils import test_image_variations, get_class_mapping
from lvq import LVQ
from sklearn.preprocessing import LabelEncoder
import pandas as pd

def load_model():
    """Load model LVQ yang sudah dilatih"""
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
    
    return model, label_encoder

def test_single_image(image_path, expected_class):
    """
    Test satu gambar dengan 5 variasi
    
    Args:
        image_path (str): Path ke gambar yang akan ditest
        expected_class (str): Kelas yang diharapkan (key dari class_mapping)
    """
    print(f"Testing gambar: {image_path}")
    print(f"Kelas diharapkan: {expected_class}")
    print("-" * 50)
    
    # Load model
    model, label_encoder = load_model()
    
    # Jalankan pengujian
    results = test_image_variations(image_path, model, label_encoder, expected_class)
    
    if results:
        print(f"Akurasi: {results['accuracy']:.1f}%")
        print(f"Prediksi benar: {results['correct_predictions']} dari {results['total_tests']}")
        print()
        
        # Tampilkan tabel hasil
        print("| No | Nama File        | Suasana      | Prediksi | Hasil |")
        print("| -- | ---------------- | ------------ | -------- | ----- |")
        
        for result in results['results']:
            print(f"| {result['no']:2d} | {result['nama_file']:<15} | {result['suasana']:<12} | {result['prediksi']:<8} | {result['hasil']} |")
        
        print()
        
        # Analisis detail
        print("Analisis Detail:")
        for result in results['results']:
            status = "BENAR" if result['is_correct'] else "SALAH"
            print(f"  {result['suasana']}: {result['prediksi']} ({status})")
            
    else:
        print("Gagal melakukan pengujian!")

def main():
    """Fungsi utama"""
    if len(sys.argv) != 3:
        print("Usage: python contoh_pengujian.py <image_path> <expected_class>")
        print("\nExpected classes:")
        class_mapping = get_class_mapping()
        for key, value in class_mapping.items():
            print(f"  {key} -> {value}")
        sys.exit(1)
    
    image_path = sys.argv[1]
    expected_class = sys.argv[2]
    
    # Validasi file
    if not os.path.exists(image_path):
        print(f"Error: File {image_path} tidak ditemukan!")
        sys.exit(1)
    
    # Validasi kelas
    class_mapping = get_class_mapping()
    if expected_class not in class_mapping:
        print(f"Error: Kelas '{expected_class}' tidak valid!")
        print("Kelas yang tersedia:")
        for key, value in class_mapping.items():
            print(f"  {key} -> {value}")
        sys.exit(1)
    
    # Jalankan pengujian
    test_single_image(image_path, expected_class)

if __name__ == "__main__":
    main() 