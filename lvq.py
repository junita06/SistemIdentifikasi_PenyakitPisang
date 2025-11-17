import numpy as np
import random
from sklearn.preprocessing import StandardScaler

class LVQ:
    def __init__(self, learning_rate=0.01, max_iter=100, n_prototypes=5):
        self.alpha = learning_rate
        self.max_iter = max_iter
        self.n_prototypes = n_prototypes
        self.prototypes = []
        self.prototype_labels = []
        self.scaler = StandardScaler()
        self.history = {'train_acc': [], 'val_acc': []}

    def fit(self, X, y, n_classes, X_val=None, y_val=None, track_accuracy=False):
        # Normalize data
        X = self.scaler.fit_transform(X)
        
        # Initialize prototypes
        self.prototypes = []
        self.prototype_labels = []
        
        # Create multiple prototypes per class
        for label in range(n_classes):
            idx = np.where(y == label)[0]
            if len(idx) < self.n_prototypes:
                # If not enough samples, duplicate existing ones
                samples = X[idx]
                while len(samples) < self.n_prototypes:
                    samples = np.vstack([samples, X[random.choice(idx)]])
            else:
                # Randomly select n_prototypes samples
                samples = X[random.sample(list(idx), self.n_prototypes)]
            
            self.prototypes.extend(samples)
            self.prototype_labels.extend([label] * self.n_prototypes)
            
        self.prototypes = np.array(self.prototypes)
        self.prototype_labels = np.array(self.prototype_labels)
        
        # Training
        initial_alpha = self.alpha
        for epoch in range(self.max_iter):
            # Shuffle training data
            indices = np.random.permutation(len(X))
            X_shuffled = X[indices]
            y_shuffled = y[indices]
            
            # Update learning rate
            self.alpha = initial_alpha * (1 - epoch/self.max_iter)
            
            for i in range(len(X_shuffled)):
                xi = X_shuffled[i]
                yi = y_shuffled[i]
                
                # Find closest prototype
                distances = np.linalg.norm(self.prototypes - xi, axis=1)
                winner_idx = np.argmin(distances)
                
                # Update winner prototype
                if self.prototype_labels[winner_idx] == yi:
                    self.prototypes[winner_idx] += self.alpha * (xi - self.prototypes[winner_idx])
                else:
                    self.prototypes[winner_idx] -= self.alpha * (xi - self.prototypes[winner_idx])
            
            # Tambahkan tracking akurasi
            if track_accuracy:
                train_pred = self.predict(X)
                train_acc = np.mean(train_pred == y)
                self.history['train_acc'].append(train_acc)
                if X_val is not None and y_val is not None:
                    val_pred = self.predict(X_val)
                    val_acc = np.mean(val_pred == y_val)
                    self.history['val_acc'].append(val_acc)

    def predict(self, X):
        # Normalize test data
        X = self.scaler.transform(X)
        
        y_pred = []
        for xi in X:
            distances = np.linalg.norm(self.prototypes - xi, axis=1)
            winner_idx = np.argmin(distances)
            y_pred.append(self.prototype_labels[winner_idx])
        return np.array(y_pred)
