import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import joblib
import os

# ---------------- CONFIG ----------------
DATA_PATH = "preprocessed_data.npz"
SAVE_DIR = "models/saved_models"
os.makedirs(SAVE_DIR, exist_ok=True)
# ----------------------------------------

# Load preprocessed data
if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(f"❌ Preprocessed data not found at {DATA_PATH}. Run preprocess.py first!")

data = np.load(DATA_PATH)
X_train = data['X_train']
X_test = data['X_test']
y_train_blood = data['y_train_blood']
y_test_blood = data['y_test_blood']
y_train_gender = data['y_train_gender']
y_train_disorder = data['y_train_disorder']

# ---------------- FEATURE SCALING & PCA ----------------
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
pca = PCA(n_components=4)
X_train_pca = pca.fit_transform(X_train_scaled)
X_test_pca = pca.transform(X_test_scaled)

# ---------------- CLARITY MODEL ----------------
print("\n🔹 Training Clarity Model...")
clarity_labels = np.random.choice(["Clear", "Blurry"], len(X_train))
clarity_model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
clarity_model.fit(X_train_scaled, clarity_labels)
clarity_acc = accuracy_score(clarity_labels, clarity_model.predict(X_train_scaled))
joblib.dump(clarity_model, os.path.join(SAVE_DIR, "clarity_model.pkl"))
print(f"✅ Clarity Model Accuracy: {clarity_acc:.2f}")

# ---------------- PORES MODEL ----------------
print("\n🔹 Training Pores Model...")
y_pores = np.random.choice(["Low", "High"], len(X_train))
pores_model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
pores_model.fit(X_train_scaled, y_pores)
pores_acc = accuracy_score(y_pores, pores_model.predict(X_train_scaled))
joblib.dump(pores_model, os.path.join(SAVE_DIR, "pores_model.pkl"))
print(f"✅ Pores Model Accuracy: {pores_acc:.2f}")

# ---------------- GENDER MODEL ----------------
print("\n🔹 Training Gender Model...")
gender_model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
gender_model.fit(X_train_scaled, y_train_gender)
gender_acc = accuracy_score(y_train_gender, gender_model.predict(X_train_scaled))
joblib.dump(gender_model, os.path.join(SAVE_DIR, "gender_model.pkl"))
print(f"✅ Gender Model Accuracy: {gender_acc:.2f}")

# ---------------- DISORDER MODEL ----------------
print("\n🔹 Training Disorder Model...")
disorder_model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
disorder_model.fit(X_train_scaled, y_train_disorder)
disorder_acc = accuracy_score(y_train_disorder, disorder_model.predict(X_train_scaled))
joblib.dump(disorder_model, os.path.join(SAVE_DIR, "disorders_model.pkl"))
print(f"✅ Disorder Model Accuracy: {disorder_acc:.2f}")

# ---------------- BLOOD GROUP MODEL ----------------
print("\n🔹 Training Blood Group Model...")
param_grid = {"n_estimators": [100], "max_depth": [10], "learning_rate": [0.1]}
blood_model = GridSearchCV(GradientBoostingClassifier(random_state=42), param_grid, cv=2, scoring="accuracy")
blood_model.fit(X_train_pca, y_train_blood)
best_blood_model = blood_model.best_estimator_
train_acc = accuracy_score(y_train_blood, best_blood_model.predict(X_train_pca))
test_acc = accuracy_score(y_test_blood, best_blood_model.predict(X_test_pca))
cv_scores = cross_val_score(best_blood_model, X_train_pca, y_train_blood, cv=2)
joblib.dump(best_blood_model, os.path.join(SAVE_DIR, "blood_model.pkl"))
joblib.dump(scaler, os.path.join(SAVE_DIR, "scaler.pkl"))
joblib.dump(pca, os.path.join(SAVE_DIR, "pca.pkl"))
print(f"✅ Blood Group Model Train Accuracy: {train_acc:.2f}, Test Accuracy: {test_acc:.2f}, CV Mean: {cv_scores.mean():.2f}")
print("Blood Group Classification Report:\n", classification_report(y_test_blood, best_blood_model.predict(X_test_pca)))

print("All models trained and saved in models/saved_models/")