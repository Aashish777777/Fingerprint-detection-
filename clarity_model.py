from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import accuracy_score
import joblib
import numpy as np

data = np.load('../preprocessed_data.npz')
X_train = data['X_train']
y_clarity = np.array(['Clear' if x[0] > 500 else 'Blurry' for x in X_train])

param_grid = {'n_estimators': [100, 150], 'max_depth': [10, 15]}
model = GridSearchCV(RandomForestClassifier(random_state=42), param_grid, cv=5)
model.fit(X_train, y_clarity)

best_model = model.best_estimator_
acc = accuracy_score(y_clarity, best_model.predict(X_train))
joblib.dump(best_model, 'saved_models/clarity_model.pkl')
print(f"Clarity Model Accuracy: {acc:.2f}")