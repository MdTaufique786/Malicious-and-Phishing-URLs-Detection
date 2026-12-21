import os
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib
from feature_extraction import URLFeatureExtractor

# 1. Create directories
os.makedirs('dataset', exist_ok=True)
os.makedirs('model', exist_ok=True)

# 2. Generate a small synthetic dataset
print("Generating dataset...")
np.random.seed(42)
safe_urls = [f"https://www.site{i}.com/home" for i in range(250)]
phish_urls = [f"http://192.168.1.{i}/login-verify-account" for i in range(250)]

df_safe = pd.DataFrame({'url': safe_urls, 'label': 0})
df_phish = pd.DataFrame({'url': phish_urls, 'label': 1})
df = pd.concat([df_safe, df_phish]).sample(frac=1, random_state=42).reset_index(drop=True)
df.to_csv('dataset/urls.csv', index=False)

# 3. Extract Features
print("Extracting features...")
extractor = URLFeatureExtractor()
X = pd.DataFrame([extractor.extract(url) for url in df['url']])
y = df['label']

# 4. Train Model
print("Training Random Forest model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# 5. Save Model
joblib.dump(model, 'model/phishing_model.pkl')
print("Model trained successfully and saved to model/phishing_model.pkl!")