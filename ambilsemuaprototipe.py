import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from lvq import LVQ

# === 1. Load dataset fitur ===
df = pd.read_csv("fitur_dataset.csv")
X = df.drop("label", axis=1).values
y = df["label"].values

# Encode label string ke angka
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# === 2. Latih model LVQ (sama seperti train_model.py) ===
model = LVQ(
    learning_rate=0.002,
    max_iter=400,
    n_prototypes=20
)
model.fit(X, y_encoded, n_classes=len(np.unique(y_encoded)))

# === 3. Ambil 1 prototipe dari setiap kelas ===
print("\n=== PROTOTIPE PERTAMA DARI SETIAP KELAS ===")
unique_labels = np.unique(model.prototype_labels)

for label in unique_labels:
    idx = np.where(model.prototype_labels == label)[0][0]  # ambil indeks pertama untuk label ini
    proto = model.prototypes[idx]
    label_name = label_encoder.inverse_transform([label])[0]
    print(f"\nKelas: {label_name}")
    print("Vektor Prototipe (dibulatkan 4 digit):")
    print(np.round(proto, 4).tolist())





