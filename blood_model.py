from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import joblib
import numpy as np

# Load data
data = np.load('../preprocessed_data.npz')
X_train = data['X_train']
X_test = data['X_test']
y_train_blood = data['y_train_blood']
y_test_blood = data['y_test_blood']

# Scaling and PCA
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
pca = PCA(n_components=4)
X_train_pca = pca.fit_transform(X_train_scaled)
X_test_pca = pca.transform(X_test_scaled)

# Hyperparameter tuning for high accuracy
param_grid = {
    'n_estimators': [100, 200],
    'max_depth': [10, 15],
    'learning_rate': [0.1, 0.05]
}
model = GridSearchCV(GradientBoostingClassifier(random_state=42), param_grid, cv=5, scoring='accuracy')
model.fit(X_train_pca, y_train_blood)

best_model = model.best_estimator_
train_acc = accuracy_score(y_train_blood, best_model.predict(X_train_pca))
test_acc = accuracy_score(y_test_blood, best_model.predict(X_test_pca))
cv_scores = cross_val_score(best_model, X_train_pca, y_train_blood, cv=5)

joblib.dump(best_model, 'saved_models/blood_model.pkl')
joblib.dump(scaler, 'saved_models/scaler.pkl')
joblib.dump(pca, 'saved_models/pca.pkl')

print(f"Blood Model - Train Acc: {train_acc:.2f}, Test Acc: {test_acc:.2f}, CV Mean: {cv_scores.mean():.2f}")
print("Classification Report:\n", classification_report(y_test_blood, best_model.predict(X_test_pca)))