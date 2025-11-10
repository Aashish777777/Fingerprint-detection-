from sklearn.svm import SVC
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import accuracy_score
import joblib
import numpy as np

data = np.load('../preprocessed_data.npz')
X_train = data['X_train']
y_pores = np.array(['High' if x[2] > 10000 else 'Low' for x in X_train])  # Based on pore count

param_grid = {'C': [1, 10], 'kernel': ['rbf', 'linear']}
model = GridSearchCV(SVC(random_state=42), param_grid, cv=5)
model.fit(X_train, y_pores)

best_model = model.best_estimator_
acc = accuracy_score(y_pores, best_model.predict(X_train))
joblib.dump(best_model, 'saved_models/pores_model.pkl')
print(f"Pores Model Accuracy: {acc:.2f}")