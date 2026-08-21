import os
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib

def generate_synthetic_dataset(num_samples: int = 1200):
    np.random.seed(42)
    
    # Feature 0: url_length (>75 suspicious)
    # Feature 1: domain_entropy (high entropy = random/obfuscated)
    # Feature 2: subdomain_count (>2 suspicious)
    # Feature 3: brand_impersonation_score (0-100)
    # Feature 4: urgency_keyword_count
    # Feature 5: payment_keyword_count
    # Feature 6: header_anomaly_flag (0 or 1)
    # Feature 7: threat_intel_match_score (0-100)
    
    benign_count = num_samples // 2
    malicious_count = num_samples // 2
    
    # Benign samples
    b_url_len = np.random.normal(35, 12, benign_count).clip(15, 80)
    b_entropy = np.random.normal(3.1, 0.4, benign_count).clip(1.5, 4.2)
    b_subdomains = np.random.choice([0, 1, 2], size=benign_count, p=[0.7, 0.25, 0.05])
    b_brand_imp = np.random.exponential(5, benign_count).clip(0, 20)
    b_urgency = np.random.choice([0, 1], size=benign_count, p=[0.85, 0.15])
    b_payment = np.random.choice([0, 1], size=benign_count, p=[0.9, 0.1])
    b_header = np.zeros(benign_count)
    b_threat = np.zeros(benign_count)
    b_target = np.zeros(benign_count)
    
    # Malicious samples
    m_url_len = np.random.normal(85, 25, malicious_count).clip(45, 200)
    m_entropy = np.random.normal(4.6, 0.5, malicious_count).clip(3.8, 6.0)
    m_subdomains = np.random.choice([2, 3, 4, 5], size=malicious_count, p=[0.3, 0.4, 0.2, 0.1])
    m_brand_imp = np.random.normal(80, 15, malicious_count).clip(30, 100)
    m_urgency = np.random.choice([1, 2, 3, 4], size=malicious_count, p=[0.3, 0.4, 0.2, 0.1])
    m_payment = np.random.choice([0, 1, 2], size=malicious_count, p=[0.2, 0.5, 0.3])
    m_header = np.random.choice([0, 1], size=malicious_count, p=[0.2, 0.8])
    m_threat = np.random.choice([0, 80, 95, 100], size=malicious_count, p=[0.3, 0.2, 0.3, 0.2])
    m_target = np.ones(malicious_count)
    
    X = np.column_stack([
        np.concatenate([b_url_len, m_url_len]),
        np.concatenate([b_entropy, m_entropy]),
        np.concatenate([b_subdomains, m_subdomains]),
        np.concatenate([b_brand_imp, m_brand_imp]),
        np.concatenate([b_urgency, m_urgency]),
        np.concatenate([b_payment, m_payment]),
        np.concatenate([b_header, m_header]),
        np.concatenate([b_threat, m_threat]),
    ])
    
    y = np.concatenate([b_target, m_target])
    
    return X, y

def train_and_save_model():
    X, y = generate_synthetic_dataset()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    clf = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    metrics = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred)),
        "recall": float(recall_score(y_test, y_pred)),
        "f1": float(f1_score(y_test, y_pred)),
    }
    
    models_dir = os.path.join(os.path.dirname(__file__), "models")
    os.makedirs(models_dir, exist_ok=True)
    model_path = os.path.join(models_dir, "phishing_rf_v1.joblib")
    
    joblib.dump({"model": clf, "metrics": metrics}, model_path)
    print(f"ML Model trained successfully! Metrics: {metrics}")
    return metrics

if __name__ == "__main__":
    train_and_save_model()
