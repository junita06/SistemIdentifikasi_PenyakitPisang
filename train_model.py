import pandas as pd
import numpy as np
import random
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns

# ===============================
# SETUP SEED UNTUK REPRODUCIBILITY
# ===============================
random.seed(42)
np.random.seed(42)

# ===============================
# DEFINISI KELAS LVQ
# ===============================
class LVQ:
    def __init__(self, learning_rate=0.005, max_iter=500, n_prototypes=30):
        self.alpha = learning_rate
        self.max_iter = max_iter
        self.n_prototypes = n_prototypes
        self.prototypes = []
        self.prototype_labels = []
        self.scaler = StandardScaler()
        self.history = {'train_acc': []}

    def fit(self, X, y, n_classes):
        X = self.scaler.fit_transform(X)
        self.prototypes = []
        self.prototype_labels = []

        # Inisialisasi prototipe
        for label in range(n_classes):
            idx = np.where(y == label)[0]
            if len(idx) < self.n_prototypes:
                samples = X[idx]
                while len(samples) < self.n_prototypes:
                    samples = np.vstack([samples, X[np.random.choice(idx)]])
            else:
                samples = X[np.random.choice(idx, self.n_prototypes, replace=False)]
            self.prototypes.extend(samples)
            self.prototype_labels.extend([label] * self.n_prototypes)

        self.prototypes = np.array(self.prototypes)
        self.prototype_labels = np.array(self.prototype_labels)

        # Pelatihan
        for epoch in range(self.max_iter):
            correct = 0
            for i in range(len(X)):
                xi = X[i]
                yi = y[i]

                distances = np.linalg.norm(self.prototypes - xi, axis=1)
                winner_idx = np.argmin(distances)
                winner_label = self.prototype_labels[winner_idx]

                if winner_label == yi:
                    self.prototypes[winner_idx] += self.alpha * (xi - self.prototypes[winner_idx])
                    correct += 1
                else:
                    self.prototypes[winner_idx] -= self.alpha * (xi - self.prototypes[winner_idx])

            acc = correct / len(X)
            self.history['train_acc'].append(acc)

    def predict(self, X):
        X = self.scaler.transform(X)
        y_pred = []
        for xi in X:
            distances = np.linalg.norm(self.prototypes - xi, axis=1)
            winner_idx = np.argmin(distances)
            winner_label = self.prototype_labels[winner_idx]
            y_pred.append(winner_label)
        return np.array(y_pred)

# ===============================
# LOAD DATASET
# ===============================
df = pd.read_csv('fitur_dataset.csv')
X = df.drop('label', axis=1).values
y = df['label'].values

# Encode label
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)

# ===============================
# INISIALISASI & LATIH MODEL LVQ
# ===============================
model = LVQ(learning_rate=0.005, max_iter=500, n_prototypes=30)
model.fit(X_train, y_train, n_classes=len(set(y_encoded)))

# ===============================
# EVALUASI
# ===============================
# Train set
y_train_pred = model.predict(X_train)
print("\n=== TRAIN SET EVALUATION ===")
print("Accuracy:", accuracy_score(y_train, y_train_pred))
print(classification_report(y_train, y_train_pred, target_names=label_encoder.classes_))

# Test set
y_test_pred = model.predict(X_test)
print("\n=== TEST SET EVALUATION ===")
print("Accuracy:", accuracy_score(y_test, y_test_pred))
print(classification_report(y_test, y_test_pred, target_names=label_encoder.classes_))

# ===============================
# VISUALISASI
# ===============================
# Confusion Matrix
plt.figure(figsize=(7,6))
sns.heatmap(confusion_matrix(y_test, y_test_pred), annot=True, fmt='d', cmap='Blues',
            xticklabels=label_encoder.classes_, yticklabels=label_encoder.classes_)
plt.title('Confusion Matrix (Test)')
plt.xlabel('Predicted')
plt.ylabel('True')
plt.tight_layout()
plt.savefig('confusion_matrix.png')
plt.close()

# Grafik Akurasi per Kelas
per_class_acc = []
for i in range(len(label_encoder.classes_)):
    acc = np.mean((y_test == i) == (y_test_pred == i))
    per_class_acc.append(acc)

plt.figure(figsize=(8,5))
plt.plot(label_encoder.classes_, per_class_acc, marker='o', color='navy')
plt.title('Akurasi Per Kelas')
plt.xlabel('Kelas')
plt.ylabel('Akurasi')
plt.tight_layout()
plt.savefig('accuracy_per_class.png')
plt.close()

# Grafik Akurasi per Epoch
plt.figure(figsize=(8,5))
plt.plot(model.history['train_acc'], label='Train Accuracy', color='blue')
plt.title('Akurasi per Epoch')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()
plt.tight_layout()
plt.savefig('accuracy_per_epoch.png')
plt.close()

