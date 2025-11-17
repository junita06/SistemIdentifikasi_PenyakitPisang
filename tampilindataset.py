import os
import matplotlib.pyplot as plt
import cv2

# Path ke folder dataset
dataset_dir = 'dataset/'

# Nama-nama kelas 
classes = ['black_sigatoka', 'healthy_leaf', 'moko_disease', 'panama_disease', 'yellow_sigatoka']

# Ukuran gambar output horizontal: rasio 5:1 (misalnya 1600x320 px)
fig = plt.figure(figsize=(16, 3.2))  # lebar 16 inci, tinggi 3.2 inci

for idx, class_name in enumerate(classes):
    class_path = os.path.join(dataset_dir, class_name)
    image_files = [f for f in os.listdir(class_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

    if not image_files:
        print(f"Tidak ada gambar di folder: {class_path}")
        continue

    image_path = os.path.join(class_path, image_files[0])
    image = cv2.imread(image_path)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    plt.subplot(1, 5, idx + 1)
    plt.imshow(image)
    plt.title(class_name.replace('_', ' ').title(), fontsize=9)
    plt.axis('off')

# Simpan sebagai PNG
plt.tight_layout()
plt.savefig('contoh_dataset_horizontal.png', dpi=100)
plt.close()

print("Gambar berhasil disimpan sebagai 'contoh_dataset_horizontal.png'")

