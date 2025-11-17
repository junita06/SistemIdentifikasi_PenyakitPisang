import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from lvq import LVQ  # pastikan lvq.py ada di folder yang sama

# === 1. Data fitur citra Panama (3).jpg ===
# [R_mean, R_std, G_mean, G_std, B_mean, B_std, Contrast, Energy, Entropy, Homogeneity]
fitur_manual = [
    0.5075, 0.2411,
    0.4158, 0.1624,
    0.1470, 0.1485,
    236.5723, 0.0669,
    11.9565, 0.2171
]
fitur_manual = np.array(fitur_manual).reshape(1, -1)

# === 2. Load dataset fitur untuk pelatihan model LVQ ===
df = pd.read_csv("fitur_dataset.csv")
X = df.drop("label", axis=1).values
y = df["label"].values

# Encode label string ke angka
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# === 3. Latih model LVQ ===
model = LVQ(
    learning_rate=0.002,
    max_iter=400,
    n_prototypes=20
)
model.fit(X, y_encoded, n_classes=len(np.unique(y_encoded)))

# === 4. Prediksi data citra tunggal ===
y_pred = model.predict(fitur_manual)
predicted_label = label_encoder.inverse_transform(y_pred)[0]

# === 5. Tampilkan hasil prediksi ===
print("=== HASIL PREDIKSI CITRA TUNGGAL ===")
print("Nama File   : Panama (3).jpg")
print("Prediksi ke :", predicted_label)
