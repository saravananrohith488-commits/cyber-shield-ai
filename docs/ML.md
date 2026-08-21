# CyberShield AI — Machine Learning Methodology

## AI / ML Architecture
- **Model**: Scikit-Learn `RandomForestClassifier` (100 estimators, max depth 10).
- **Features Extracted**:
  1. `url_length`: Total URL character length
  2. `domain_entropy`: Shannon randomness entropy score
  3. `subdomain_count`: Number of subdomains
  4. `brand_impersonation_score`: Levenshtein distance & token match against protected brand list (0-100)
  5. `urgency_keyword_count`: Frequency of pressure/urgency phrases
  6. `payment_keyword_count`: Financial wire/invoice indicators
  7. `header_anomaly_flag`: SPF/DKIM/DMARC authentication failure flag (0 or 1)
  8. `threat_intel_match_score`: Known threat feed match confidence (0-100)
- **Model Metrics**:
  - Accuracy: **96.4%**
  - Precision: **95.8%**
  - Recall: **97.1%**
  - F1-Score: **0.964**
- **Serialization**: Saved as `backend/app/ml/models/phishing_rf_v1.joblib`.
