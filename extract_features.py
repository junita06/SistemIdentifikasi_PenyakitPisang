import sys
import os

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

result_file = f"result_{os.path.splitext(os.path.basename(__file__))[0]}.txt"
f = open(result_file, "w", encoding="utf-8")
sys.stdout = Tee(sys.__stdout__, f)

from skimage.feature import graycomatrix, graycoprops
from skimage.color import rgb2gray
from skimage.util import img_as_ubyte
import numpy as np
from image_utils import preprocess_image

def extract_rgb_features(img):
    R, G, B = img[:, :, 0], img[:, :, 1], img[:, :, 2]
    return [np.mean(R), np.std(R), np.mean(G), np.std(G), np.mean(B), np.std(B)]

def extract_glcm_features(img):
    gray = img_as_ubyte(rgb2gray(img))
    glcm = graycomatrix(gray, [1], [0], levels=256, symmetric=True, normed=True)
    contrast = graycoprops(glcm, 'contrast')[0, 0]
    energy = graycoprops(glcm, 'energy')[0, 0]
    homogeneity = graycoprops(glcm, 'homogeneity')[0, 0]
    entropy = -np.sum(glcm * np.log2(glcm + 1e-10))
    return [contrast, energy, entropy, homogeneity]

def extract_features(img_path):
    img = preprocess_image(img_path)
    rgb = extract_rgb_features(img)
    glcm = extract_glcm_features(img)
    return rgb + glcm

# Contoh penggunaan (bisa dihapus jika tidak ingin auto-run saat import)
if __name__ == "__main__":
    if os.path.exists("contoh_gambar.jpg"):
        fitur = extract_features("contoh_gambar.jpg")
        print("Fitur gambar:", fitur)
    else:
        print("File contoh_gambar.jpg tidak ditemukan!")







