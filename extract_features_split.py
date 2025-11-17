from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from skimage.feature import graycomatrix, graycoprops
from skimage.color import rgb2gray
from skimage.util import img_as_ubyte
from utils import preprocess_image  # fungsi resize + normalisasi

import os

# === Tahap 1: Ekstraksi RGB ===
def extract_rgb_features(img):
    R, G, B = img[:, :, 0], img[:, :, 1], img[:, :, 2]
    mean_std_rgb = [
        np.mean(R), np.std(R),
        np.mean(G), np.std(G),
        np.mean(B), np.std(B)
    ]
    return mean_std_rgb

# === Tahap 2: Ekstraksi GLCM ===
def extract_glcm_features(img):
    gray = img_as_ubyte(rgb2gray(img))
    glcm = graycomatrix(gray, [1], [0], levels=256, symmetric=True, normed=True)
    contrast = graycoprops(glcm, 'contrast')[0, 0]
    energy = graycoprops(glcm, 'energy')[0, 0]
    homogeneity = graycoprops(glcm, 'homogeneity')[0, 0]
    entropy = -np.sum(glcm * np.log2(glcm + 1e-10))
    return [contrast, energy, entropy, homogeneity]

# === Jalankan untuk 1 gambar dan tampilkan hasil masing-masing ===
from tabulate import tabulate

if __name__ == "__main__":
    path = "dataset/panama_disease/Panama  (3).jpg"

    if os.path.exists(path):
        img = preprocess_image(path)

        # Ekstraksi fitur
        fitur_rgb = extract_rgb_features(img)
        fitur_glcm = extract_glcm_features(img)

        # Gabungkan hasil ke format tabel
        table = [
            ["Nama File", os.path.basename(path)],
            ["R Mean", f"{fitur_rgb[0]:.4f}"],
            ["R Std Dev", f"{fitur_rgb[1]:.4f}"],
            ["G Mean", f"{fitur_rgb[2]:.4f}"],
            ["G Std Dev", f"{fitur_rgb[3]:.4f}"],
            ["B Mean", f"{fitur_rgb[4]:.4f}"],
            ["B Std Dev", f"{fitur_rgb[5]:.4f}"],
            ["Contrast", f"{fitur_glcm[0]:.4f}"],
            ["Energy", f"{fitur_glcm[1]:.4f}"],
            ["Entropy", f"{fitur_glcm[2]:.4f}"],
            ["Homogeneity", f"{fitur_glcm[3]:.4f}"]
        ]

        print("\n=== TABEL HASIL EKSTRAKSI FITUR ===")
        print(tabulate(table, tablefmt="grid"))

    else:
        print("File tidak ditemukan:", path)

