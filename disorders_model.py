from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import accuracy_score
import joblib
import numpy as np

data = np.load('../preprocessed_data.npz')
X_train = data['X_train']
y_disorder = data['y_train_disorder']

param_grid = {'n_estimators': [100, 150], 'max_depth': [10, 15]}
model = GridSearchCV(RandomForestClassifier(random_state=42), param_grid, cv=5)
model.fit(X_train, y_disorder)

best_model = model.best_estimator_
acc = accuracy_score(y_disorder, best_model.predict(X_train))
joblib.dump(best_model, 'saved_models/disorders_model.pkl')
print(f"Disorders Model Accuracy: {acc:.2f}")