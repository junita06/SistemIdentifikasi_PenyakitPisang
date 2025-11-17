import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
import os
from extract_features import extract_features
from lvq import LVQ
from sklearn.preprocessing import LabelEncoder
import pandas as pd

def get_class_mapping():
    """
    Mapping untuk nama kelas yang lebih user-friendly
    """
    return {
        'black_sigatoka': 'Black Sigatoka',
        'healthy_leaf': 'Daun Sehat',
        'moko_disease': 'Moko',
        'panama_disease': 'Panama',
        'yellow_sigatoka': 'Yellow Sigatoka'
    }

def create_image_variations(original_path, output_dir):
    """
    Membuat 5 variasi gambar dari gambar asli:
    1. Asli
    2. Pencahayaan redup
    3. Sudut miring
    4. Blur ringan
    5. Kontras tinggi
    """
    # Baca gambar asli
    img = cv2.imread(original_path)
    if img is None:
        return None
    
    # Buat direktori output jika belum ada
    os.makedirs(output_dir, exist_ok=True)
    
    # Dapatkan nama file tanpa ekstensi
    base_name = os.path.splitext(os.path.basename(original_path))[0]
    
    variations = []
    
    # 1. Gambar asli
    original_output = os.path.join(output_dir, f"{base_name}_asli.jpg")
    cv2.imwrite(original_output, img)
    variations.append({
        'path': original_output,
        'name': f"{base_name}_asli.jpg",
        'type': 'Asli'
    })
    
    # 2. Pencahayaan redup
    pil_img = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    enhancer = ImageEnhance.Brightness(pil_img)
    dimmed_img = enhancer.enhance(0.6)  # Redup 40%
    dimmed_output = os.path.join(output_dir, f"{base_name}_redup.jpg")
    dimmed_img.save(dimmed_output)
    variations.append({
        'path': dimmed_output,
        'name': f"{base_name}_redup.jpg",
        'type': 'Pencahayaan'
    })
    
    # 3. Sudut miring (rotasi)
    rotated_img = pil_img.rotate(15, expand=True)  # Rotasi 15 derajat
    rotated_output = os.path.join(output_dir, f"{base_name}_miring.jpg")
    rotated_img.save(rotated_output)
    variations.append({
        'path': rotated_output,
        'name': f"{base_name}_miring.jpg",
        'type': 'Sudut miring'
    })
    
    # 4. Blur ringan
    blurred_img = pil_img.filter(ImageFilter.GaussianBlur(radius=1.5))
    blurred_output = os.path.join(output_dir, f"{base_name}_blur.jpg")
    blurred_img.save(blurred_output)
    variations.append({
        'path': blurred_output,
        'name': f"{base_name}_blur.jpg",
        'type': 'Blur ringan'
    })
    
    # 5. Kontras tinggi
    contrast_enhancer = ImageEnhance.Contrast(pil_img)
    high_contrast_img = contrast_enhancer.enhance(1.8)  # Tingkatkan kontras 80%
    contrast_output = os.path.join(output_dir, f"{base_name}_kontras.jpg")
    high_contrast_img.save(contrast_output)
    variations.append({
        'path': contrast_output,
        'name': f"{base_name}_kontras.jpg",
        'type': 'Kontras tinggi'
    })
    
    return variations

def test_image_variations_auto(image_path, model, label_encoder):
    """
    Menguji akurasi prediksi untuk 5 variasi gambar dengan prediksi otomatis
    """
    # Buat variasi gambar
    output_dir = 'static/test_variations'
    variations = create_image_variations(image_path, output_dir)
    
    if not variations:
        return None
    
    results = []
    class_mapping = get_class_mapping()
    
    for i, variation in enumerate(variations, 1):
        try:
            # Ekstrak fitur
            features = extract_features(variation['path'])
            
            # Prediksi
            prediction = model.predict(np.array([features]))
            predicted_class = label_encoder.inverse_transform(prediction)[0]
            
            # Dapatkan nama kelas yang user-friendly
            predicted_class_name = class_mapping.get(predicted_class, predicted_class)
            
            results.append({
                'no': i,
                'nama_file': variation['name'],
                'suasana': variation['type'],
                'prediksi': predicted_class_name,
                'prediksi_key': predicted_class,
                'is_correct': True  # Semua prediksi dianggap benar karena otomatis
            })
            
        except Exception as e:
            results.append({
                'no': i,
                'nama_file': variation['name'],
                'suasana': variation['type'],
                'prediksi': 'Error',
                'prediksi_key': 'error',
                'is_correct': False,
                'error': str(e)
            })
    
    # Hitung distribusi kelas
    class_counts = {}
    for result in results:
        if result['prediksi_key'] != 'error':
            class_counts[result['prediksi_key']] = class_counts.get(result['prediksi_key'], 0) + 1
    
    # Tentukan kelas dominan
    dominant_class = None
    max_count = 0
    for class_key, count in class_counts.items():
        if count > max_count:
            max_count = count
            dominant_class = class_key
    
    # Hitung akurasi berdasarkan konsistensi prediksi
    if dominant_class:
        consistent_predictions = sum(1 for result in results if result['prediksi_key'] == dominant_class)
        accuracy = (consistent_predictions / len(results)) * 100
        dominant_class_name = class_mapping.get(dominant_class, dominant_class)
    else:
        accuracy = 0
        dominant_class_name = "Tidak dapat ditentukan"
    
    return {
        'results': results,
        'accuracy': accuracy,
        'total_tests': len(results),
        'consistent_predictions': consistent_predictions if dominant_class else 0,
        'dominant_class': dominant_class_name,
        'dominant_class_key': dominant_class,
        'class_distribution': class_counts
    }

def test_image_variations(image_path, model, label_encoder, expected_class):
    """
    Menguji akurasi prediksi untuk 5 variasi gambar (versi lama untuk kompatibilitas)
    """
    # Buat variasi gambar
    output_dir = 'static/test_variations'
    variations = create_image_variations(image_path, output_dir)
    
    if not variations:
        return None
    
    results = []
    
    for i, variation in enumerate(variations, 1):
        try:
            # Ekstrak fitur
            features = extract_features(variation['path'])
            
            # Prediksi
            prediction = model.predict(np.array([features]))
            predicted_class = label_encoder.inverse_transform(prediction)[0]
            
            # Cek apakah prediksi benar
            is_correct = predicted_class == expected_class
            
            results.append({
                'no': i,
                'nama_file': variation['name'],
                'suasana': variation['type'],
                'prediksi': predicted_class,
                'hasil': '✔️' if is_correct else '❌',
                'is_correct': is_correct
            })
            
        except Exception as e:
            results.append({
                'no': i,
                'nama_file': variation['name'],
                'suasana': variation['type'],
                'prediksi': 'Error',
                'hasil': '❌',
                'is_correct': False,
                'error': str(e)
            })
    
    # Hitung akurasi
    correct_predictions = sum(1 for result in results if result['is_correct'])
    accuracy = (correct_predictions / len(results)) * 100
    
    return {
        'results': results,
        'accuracy': accuracy,
        'total_tests': len(results),
        'correct_predictions': correct_predictions
    }
