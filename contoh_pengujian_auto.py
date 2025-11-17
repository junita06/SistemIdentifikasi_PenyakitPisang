#!/usr/bin/env python3
"""
Contoh penggunaan fitur pengujian otomatis
Script ini menunjukkan bagaimana menggunakan fungsi pengujian otomatis
"""

import os
import sys
from utils import test_image_variations_auto, get_class_mapping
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

def test_single_image_auto(image_path):
    """
    Test satu gambar dengan 5 variasi secara otomatis
    
    Args:
        image_path (str): Path ke gambar yang akan ditest
    """
    print(f"Testing gambar: {image_path}")
    print("=" * 60)
    
    # Load model
    model, label_encoder = load_model()
    
    # Jalankan pengujian otomatis
    results = test_image_variations_auto(image_path, model, label_encoder)
    
    if results:
        print(f"Kelas Dominan: {results['dominant_class']}")
        print(f"Konsistensi: {results['accuracy']:.1f}%")
        print(f"Prediksi konsisten: {results['consistent_predictions']} dari {results['total_tests']}")
        print()
        
        # Tampilkan distribusi kelas
        print("📊 Distribusi Prediksi:")
        class_mapping = get_class_mapping()
        for class_key, count in results['class_distribution'].items():
            class_name = class_mapping.get(class_key, class_key)
            print(f"  {class_name}: {count} prediksi")
        print()
        
        # Tampilkan tabel hasil
        print("| No | Nama File        | Suasana      | Prediksi |")
        print("| -- | ---------------- | ------------ | -------- |")
        
        for result in results['results']:
            print(f"| {result['no']:2d} | {result['nama_file']:<15} | {result['suasana']:<12} | {result['prediksi']:<8} |")
        
        print()
        
        # Analisis detail
        print("Analisis Detail:")
        for result in results['results']:
            print(f"  {result['suasana']}: {result['prediksi']}")
            
    else:
        print("Gagal melakukan pengujian!")

def main():
    """Fungsi utama"""
    if len(sys.argv) != 2:
        print("Usage: python contoh_pengujian_auto.py <image_path>")
        print("\nContoh:")
        print("  python contoh_pengujian_auto.py dataset/moko_disease/Moko Disease (1).jpg")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    # Validasi file
    if not os.path.exists(image_path):
        print(f"Error: File {image_path} tidak ditemukan!")
        sys.exit(1)
    
    # Jalankan pengujian otomatis
    test_single_image_auto(image_path)

if __name__ == "__main__":
    main() 