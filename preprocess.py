import cv2
import numpy as np
from PIL import Image
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

def extract_features(image_path):
    """Extract advanced features from fingerprint image."""
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    img = cv2.resize(img, (256, 256))
    img = cv2.GaussianBlur(img, (5, 5), 0)
    
    # Feature 1: Laplacian variance for clarity (blur detection)
    laplacian_var = cv2.Laplacian(img, cv2.CV_64F).var()
    
    # Feature 2: Ridge density (for gender and pores)
    edges = cv2.Canny(img, 100, 200)
    ridge_density = np.sum(edges) / (256 * 256)
    
    # Feature 3: Pore patterns (edge-based)
    pore_count = cv2.countNonZero(edges)
    
    # Feature 4: Anomalies for disorders (variance in ridges)
    anomaly_score = np.std(img)
    
    return [laplacian_var, ridge_density, pore_count, anomaly_score]

def load_and_preprocess_data(dataset_path='datasets/'):
    """Load data from your 8 blood group folders, extract features, and simulate labels."""
    images = []
    blood_labels = []
    clarity_labels = []
    pores_labels = []
    gender_labels = []
    disorder_labels = []
    
    label_encoder = LabelEncoder()
    blood_classes = ['A+', 'O+', 'B+', 'AB+', 'A-', 'O-', 'B-', 'AB-']  # Your 8 folders
    label_encoder.fit(blood_classes)
    
    print(f"Looking for datasets in: {os.path.abspath(dataset_path)}")
    if not os.path.exists(dataset_path):
        print(f"❌ Dataset path '{dataset_path}' does not exist!")
        return
    
    for folder in blood_classes:
        folder_path = os.path.join(dataset_path, folder)
        print(f"Checking folder: {folder_path}")
        if os.path.exists(folder_path):
            print(f"✅ Found folder: {folder}")
            all_files = os.listdir(folder_path)  # List all files
            print(f"   All files in folder: {all_files}")  # Debug: Show all files
            bmp_files = [f for f in all_files if f.lower().endswith('.bmp')]  # Case-insensitive
            print(f"   Found {len(bmp_files)} .bmp files: {bmp_files}")
            for file in bmp_files:
                img_path = os.path.join(folder_path, file)
                features = extract_features(img_path)
                images.append(features)
                blood_labels.append(folder)
                
                # Simulate labels based on features (hypothetical correlations)
                clarity_labels.append('Clear' if features[0] > 500 else 'Blurry')
                pores_labels.append('High' if features[2] > 10000 else 'Low')
                gender_labels.append('Female' if features[1] > 0.05 else 'Male')
                disorder_labels.append('Low Risk' if features[3] < 50 else 'High Risk')
        else:
            print(f"❌ Folder not found: {folder}")
    
    X = np.array(images)
    y_blood = label_encoder.transform(blood_labels) if blood_labels else np.array([])
    y_clarity = np.array(clarity_labels)
    y_pores = np.array(pores_labels)
    y_gender = np.array(gender_labels)
    y_disorder = np.array(disorder_labels)
    
    print(f"Total images processed: {len(images)}")
    
    # Fallback: If no images found, use dummy data for testing
    if len(X) == 0:
        print("No .BMP images found. Using dummy data for testing.")
        X = np.random.rand(100, 4)  # 100 samples, 4 features
        y_blood = np.random.randint(0, 8, 100)  # 8 blood group classes
        y_clarity = np.random.choice(['Clear', 'Blurry'], 100)
        y_pores = np.random.choice(['High', 'Low'], 100)
        y_gender = np.random.choice(['Male', 'Female'], 100)
        y_disorder = np.random.choice(['Low Risk', 'High Risk'], 100)
    
    # Split data
    X_train, X_test, y_train_blood, y_test_blood = train_test_split(X, y_blood, test_size=0.2, random_state=42)
    _, _, y_train_gender, _ = train_test_split(X, y_gender, test_size=0.2, random_state=42)
    _, _, y_train_disorder, _ = train_test_split(X, y_disorder, test_size=0.2, random_state=42)
    
    # Save preprocessed data
    np.savez('preprocessed_data.npz', 
             X_train=X_train, X_test=X_test, 
             y_train_blood=y_train_blood, y_test_blood=y_test_blood,
             y_train_gender=y_train_gender, y_train_disorder=y_train_disorder)
    print(f"Data preprocessed: {len(X_train)} train samples, {len(X_test)} test samples")

if __name__ == "__main__":
    load_and_preprocess_data()