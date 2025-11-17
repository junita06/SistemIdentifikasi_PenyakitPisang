import sys
import os
result_file = f"result_{os.path.splitext(os.path.basename(__file__))[0]}.txt"
sys.stdout = open(result_file, "w", encoding="utf-8")

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import numpy as np

# 1. Baca dataset fitur
df = pd.read_csv('fitur_dataset.csv')

# 2. Pisahkan fitur dan label
X = df.drop('label', axis=1).values
y = df['label'].values

# 3. Encode label string ke angka
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# 4. Split data: 80% train, 20% test
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42
)

# 5. (Opsional) Simpan hasil split ke file .npy
np.save('X_train.npy', X_train)
np.save('X_test.npy', X_test)
np.save('y_train.npy', y_train)
np.save('y_test.npy', y_test)

print("Pembagian data selesai.")
print(f"Jumlah data train : {len(X_train)}")
print(f"Jumlah data test  : {len(X_test)}")
