import sys
import os
import numpy as np
from tabulate import tabulate
from utils import preprocess_image
from skimage.feature import graycomatrix, graycoprops
from skimage.color import rgb2gray
from skimage.util import img_as_ubyte

# === Class Tee (seperti sebelumnya) ===
class Tee(object):
    def __init__(self, *files):
        self.files = files
    def write(self, obj):
        for f in self.files:
            f.write(obj)
            f.flush()
    def flush(self):
        for f in self.files:
            f.flush()

# Simpan hasil print ke file
result_file = f"result_{os.path.splitext(os.path.basename(__file__))[0]}.txt"
f = open(result_file, "w", encoding="utf-8")
sys.stdout = Tee(sys.__stdout__, f)

# === Ekstraksi RGB ===
def extract_rgb_features(img):
    R, G, B = img[:, :, 0], img[:, :, 1], img[:, :, 2]
    return [np.mean(R), np.std(R), np.mean(G), np.std(G), np.mean(B), np.std(B)]

# === Ekstraksi GLCM ===
def extract_glcm_features(img):
    gray = img_as_ubyte(rgb2gray(img))
    glcm = graycomatrix(gray, [1], [0], levels=256, symmetric=True, normed=True)
    contrast = graycoprops(glcm, 'contrast')[0, 0]
    energy = graycoprops(glcm, 'energy')[0, 0]
    homogeneity = graycoprops(glcm, 'homogeneity')[0, 0]
    entropy = -np.sum(glcm * np.log2(glcm + 1e-10))
    return [contrast, energy, entropy, homogeneity]

# === Ekstraksi Gabungan ===
def extract_features(img_path):
    img = preprocess_image(img_path)
    return extract_rgb_features(img) + extract_glcm_features(img)

# === Main ===
if __name__ == "__main__":
    dataset_path = 'dataset'
    headers = [
        "No", "Kelas", "Nama File",
        "R Mean", "R Std", "G Mean", "G Std", "B Mean", "B Std",
        "Contrast", "Energy", "Entropy", "Homogeneity"
    ]
    table = []
    count = 1

    for label in os.listdir(dataset_path):
        class_folder = os.path.join(dataset_path, label)
        if not os.path.isdir(class_folder):
            continue
        for filename in os.listdir(class_folder):
            if filename.lower().endswith('.jpg'):
                path = os.path.join(class_folder, filename)
                fitur = extract_features(path)
                row = [count, label, filename] + [round(val, 4) for val in fitur]
                table.append(row)
                count += 1

    print("\n=== TABEL HASIL EKSTRAKSI FITUR SEMUA DATASET ===")
    print(tabulate(table, headers=headers, tablefmt="grid"))
    print(f"\nHasil disimpan di {result_file}")