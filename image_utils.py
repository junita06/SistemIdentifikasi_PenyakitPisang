import numpy as np
from PIL import Image

def preprocess_image(img_path, size=(120, 120)):
    """
    Preprocess gambar untuk ekstraksi fitur
    
    Args:
        img_path (str): Path ke file gambar
        size (tuple): Ukuran resize (width, height)
    
    Returns:
        numpy.ndarray: Array gambar yang sudah diresize dan dinormalisasi
    """
    img = Image.open(img_path).resize(size)
    img = np.array(img) / 255.0
    return img 