import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    classification_report, accuracy_score,
    precision_score, recall_score, f1_score,
    confusion_matrix, roc_auc_score, roc_curve
)
from sklearn.model_selection import (
    train_test_split, GridSearchCV,
    StratifiedKFold
)
import os

# File paths
DATA_PATH = "data/India_Seasonal_Climate_Data_with_State.csv"
MODEL_PATH = "model.joblib"
LABEL_MAP_PATH = "label_map.joblib"
CM_PLOT_PATH = "confusion_matrix.png"
ROC_PLOT_PATH = "roc_curve.png"

# Load and clean dataset - note 'season' lowercase as in your CSV
df = pd.read_csv(DATA_PATH).dropna(subset=['NDVI', 'NDWI', 'LST', 'State', 'season'])

# State-season thresholds for all 28 Indian states including Delhi
state_season_thresholds = {
    # Northern states
    ("Jammu & Kashmir", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.40, "ndvi_risk": 0.18, "ndwi_low": 0.08, "ndwi_high": 0.25, "ndwi_risk": 0.08, "lst_risk": 42},
    ("Jammu & Kashmir", "Monsoon"): {"ndvi_low": 0.38, "ndvi_high": 0.70, "ndvi_risk": 0.38, "ndwi_low": 0.18, "ndwi_high": 0.45, "ndwi_risk": 0.18, "lst_risk": 36},
    ("Jammu & Kashmir", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.75, "ndvi_risk": 0.40, "ndwi_low": 0.20, "ndwi_high": 0.50, "ndwi_risk": 0.20, "lst_risk": 28},

    ("Himachal Pradesh", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.40, "ndvi_risk": 0.18, "ndwi_low": 0.08, "ndwi_high": 0.25, "ndwi_risk": 0.08, "lst_risk": 42},
    ("Himachal Pradesh", "Monsoon"): {"ndvi_low": 0.38, "ndvi_high": 0.70, "ndvi_risk": 0.38, "ndwi_low": 0.18, "ndwi_high": 0.45, "ndwi_risk": 0.18, "lst_risk": 36},
    ("Himachal Pradesh", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.75, "ndvi_risk": 0.40, "ndwi_low": 0.20, "ndwi_high": 0.50, "ndwi_risk": 0.20, "lst_risk": 28},

    ("Punjab", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.40, "ndvi_risk": 0.18, "ndwi_low": 0.08, "ndwi_high": 0.25, "ndwi_risk": 0.08, "lst_risk": 42},
    ("Punjab", "Monsoon"): {"ndvi_low": 0.38, "ndvi_high": 0.70, "ndvi_risk": 0.38, "ndwi_low": 0.18, "ndwi_high": 0.45, "ndwi_risk": 0.18, "lst_risk": 36},
    ("Punjab", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.75, "ndvi_risk": 0.40, "ndwi_low": 0.20, "ndwi_high": 0.50, "ndwi_risk": 0.20, "lst_risk": 28},

    ("Uttarakhand", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.40, "ndvi_risk": 0.18, "ndwi_low": 0.08, "ndwi_high": 0.25, "ndwi_risk": 0.08, "lst_risk": 42},
    ("Uttarakhand", "Monsoon"): {"ndvi_low": 0.38, "ndvi_high": 0.70, "ndvi_risk": 0.38, "ndwi_low": 0.18, "ndwi_high": 0.45, "ndwi_risk": 0.18, "lst_risk": 36},
    ("Uttarakhand", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.75, "ndvi_risk": 0.40, "ndwi_low": 0.20, "ndwi_high": 0.50, "ndwi_risk": 0.20, "lst_risk": 28},

    # Middle/central states
    ("Haryana", "Summer"): {"ndvi_low": 0.20, "ndvi_high": 0.38, "ndvi_risk": 0.20, "ndwi_low": 0.10, "ndwi_high": 0.28, "ndwi_risk": 0.10, "lst_risk": 40},
    ("Haryana", "Monsoon"): {"ndvi_low": 0.30, "ndvi_high": 0.65, "ndvi_risk": 0.30, "ndwi_low": 0.20, "ndwi_high": 0.42, "ndwi_risk": 0.20, "lst_risk": 33},
    ("Haryana", "Winter"): {"ndvi_low": 0.35, "ndvi_high": 0.62, "ndvi_risk": 0.35, "ndwi_low": 0.25, "ndwi_high": 0.50, "ndwi_risk": 0.25, "lst_risk": 24},

    ("Uttar Pradesh", "Summer"): {"ndvi_low": 0.20, "ndvi_high": 0.38, "ndvi_risk": 0.20, "ndwi_low": 0.10, "ndwi_high": 0.28, "ndwi_risk": 0.10, "lst_risk": 40},
    ("Uttar Pradesh", "Monsoon"): {"ndvi_low": 0.30, "ndvi_high": 0.65, "ndvi_risk": 0.30, "ndwi_low": 0.20, "ndwi_high": 0.42, "ndwi_risk": 0.20, "lst_risk": 33},
    ("Uttar Pradesh", "Winter"): {"ndvi_low": 0.35, "ndvi_high": 0.62, "ndvi_risk": 0.35, "ndwi_low": 0.25, "ndwi_high": 0.50, "ndwi_risk": 0.25, "lst_risk": 24},

    ("Bihar", "Summer"): {"ndvi_low": 0.20, "ndvi_high": 0.38, "ndvi_risk": 0.20, "ndwi_low": 0.10, "ndwi_high": 0.28, "ndwi_risk": 0.10, "lst_risk": 40},
    ("Bihar", "Monsoon"): {"ndvi_low": 0.30, "ndvi_high": 0.65, "ndvi_risk": 0.30, "ndwi_low": 0.20, "ndwi_high": 0.42, "ndwi_risk": 0.20, "lst_risk": 33},
    ("Bihar", "Winter"): {"ndvi_low": 0.35, "ndvi_high": 0.62, "ndvi_risk": 0.35, "ndwi_low": 0.25, "ndwi_high": 0.50, "ndwi_risk": 0.25, "lst_risk": 24},

    ("Chhattisgarh", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.35, "ndvi_risk": 0.18, "ndwi_low": 0.10, "ndwi_high": 0.30, "ndwi_risk": 0.10, "lst_risk": 40},
    ("Chhattisgarh", "Monsoon"): {"ndvi_low": 0.30, "ndvi_high": 0.62, "ndvi_risk": 0.30, "ndwi_low": 0.20, "ndwi_high": 0.40, "ndwi_risk": 0.20, "lst_risk": 33},
    ("Chhattisgarh", "Winter"): {"ndvi_low": 0.32, "ndvi_high": 0.60, "ndvi_risk": 0.32, "ndwi_low": 0.25, "ndwi_high": 0.45, "ndwi_risk": 0.25, "lst_risk": 24},

    # Western states
    ("Rajasthan", "Summer"): {"ndvi_low": 0.11, "ndvi_high": 0.24, "ndvi_risk": 0.11, "ndwi_low": -0.15, "ndwi_high": 0.12, "ndwi_risk": -0.15, "lst_risk": 43},
    ("Rajasthan", "Monsoon"): {"ndvi_low": 0.20, "ndvi_high": 0.55, "ndvi_risk": 0.20, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 37},
    ("Rajasthan", "Winter"): {"ndvi_low": 0.32, "ndvi_high": 0.60, "ndvi_risk": 0.32, "ndwi_low": 0.20, "ndwi_high": 0.45, "ndwi_risk": 0.20, "lst_risk": 29},

    ("Gujarat", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.30, "ndvi_risk": 0.18, "ndwi_low": 0.08, "ndwi_high": 0.25, "ndwi_risk": 0.08, "lst_risk": 43},
    ("Gujarat", "Monsoon"): {"ndvi_low": 0.28, "ndvi_high": 0.55, "ndvi_risk": 0.28, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 37},
    ("Gujarat", "Winter"): {"ndvi_low": 0.32, "ndvi_high": 0.60, "ndvi_risk": 0.32, "ndwi_low": 0.20, "ndwi_high": 0.45, "ndwi_risk": 0.20, "lst_risk": 29},

    ("Maharashtra", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.32, "ndvi_risk": 0.18, "ndwi_low": 0.08, "ndwi_high": 0.27, "ndwi_risk": 0.08, "lst_risk": 42},
    ("Maharashtra", "Monsoon"): {"ndvi_low": 0.28, "ndvi_high": 0.60, "ndvi_risk": 0.28, "ndwi_low": 0.15, "ndwi_high": 0.41, "ndwi_risk": 0.15, "lst_risk": 40},
    ("Maharashtra", "Winter"): {"ndvi_low": 0.30, "ndvi_high": 0.65, "ndvi_risk": 0.30, "ndwi_low": 0.25, "ndwi_high": 0.50, "ndwi_risk": 0.25, "lst_risk": 28},

    ("Goa", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.32, "ndvi_risk": 0.18, "ndwi_low": 0.10, "ndwi_high": 0.27, "ndwi_risk": 0.10, "lst_risk": 38},
    ("Goa", "Monsoon"): {"ndvi_low": 0.28, "ndvi_high": 0.60, "ndvi_risk": 0.28, "ndwi_low": 0.20, "ndwi_high": 0.41, "ndwi_risk": 0.20, "lst_risk": 34},
    ("Goa", "Winter"): {"ndvi_low": 0.30, "ndvi_high": 0.65, "ndvi_risk": 0.30, "ndwi_low": 0.25, "ndwi_high": 0.50, "ndwi_risk": 0.25, "lst_risk": 28},

    # Southern states
    ("Karnataka", "Summer"): {"ndvi_low": 0.14, "ndvi_high": 0.32, "ndvi_risk": 0.14, "ndwi_low": -0.08, "ndwi_high": 0.27, "ndwi_risk": -0.08, "lst_risk": 42},
    ("Karnataka", "Monsoon"): {"ndvi_low": 0.35, "ndvi_high": 0.60, "ndvi_risk": 0.35, "ndwi_low": 0.15, "ndwi_high": 0.41, "ndwi_risk": 0.15, "lst_risk": 40},
    ("Karnataka", "Winter"): {"ndvi_low": 0.28, "ndvi_high": 0.55, "ndvi_risk": 0.28, "ndwi_low": 0.10, "ndwi_high": 0.37, "ndwi_risk": 0.10, "lst_risk": 35},

    ("Tamil Nadu", "Summer"): {"ndvi_low": 0.14, "ndvi_high": 0.32, "ndvi_risk": 0.14, "ndwi_low": -0.08, "ndwi_high": 0.27, "ndwi_risk": -0.08, "lst_risk": 42},
    ("Tamil Nadu", "Monsoon"): {"ndvi_low": 0.30, "ndvi_high": 0.58, "ndvi_risk": 0.30, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 40},
    ("Tamil Nadu", "Winter"): {"ndvi_low": 0.28, "ndvi_high": 0.55, "ndvi_risk": 0.28, "ndwi_low": 0.12, "ndwi_high": 0.38, "ndwi_risk": 0.12, "lst_risk": 35},

    ("Andhra Pradesh", "Summer"): {"ndvi_low": 0.16, "ndvi_high": 0.34, "ndvi_risk": 0.16, "ndwi_low": -0.05, "ndwi_high": 0.25, "ndwi_risk": -0.05, "lst_risk": 43},
    ("Andhra Pradesh", "Monsoon"): {"ndvi_low": 0.35, "ndvi_high": 0.60, "ndvi_risk": 0.35, "ndwi_low": 0.18, "ndwi_high": 0.42, "ndwi_risk": 0.18, "lst_risk": 39},
    ("Andhra Pradesh", "Winter"): {"ndvi_low": 0.30, "ndvi_high": 0.58, "ndvi_risk": 0.30, "ndwi_low": 0.12, "ndwi_high": 0.38, "ndwi_risk": 0.12, "lst_risk": 34},

    ("Telangana", "Summer"): {"ndvi_low": 0.14, "ndvi_high": 0.32, "ndvi_risk": 0.14, "ndwi_low": -0.07, "ndwi_high": 0.27, "ndwi_risk": -0.07, "lst_risk": 42},
    ("Telangana", "Monsoon"): {"ndvi_low": 0.33, "ndvi_high": 0.60, "ndvi_risk": 0.33, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 40},
    ("Telangana", "Winter"): {"ndvi_low": 0.28, "ndvi_high": 0.54, "ndvi_risk": 0.28, "ndwi_low": 0.10, "ndwi_high": 0.37, "ndwi_risk": 0.10, "lst_risk": 35},

    # Eastern states
    ("West Bengal", "Summer"): {"ndvi_low": 0.20, "ndvi_high": 0.40, "ndvi_risk": 0.20, "ndwi_low": 0.05, "ndwi_high": 0.30, "ndwi_risk": 0.05, "lst_risk": 39},
    ("West Bengal", "Monsoon"): {"ndvi_low": 0.35, "ndvi_high": 0.65, "ndvi_risk": 0.35, "ndwi_low": 0.20, "ndwi_high": 0.45, "ndwi_risk": 0.20, "lst_risk": 34},
    ("West Bengal", "Winter"): {"ndvi_low": 0.30, "ndvi_high": 0.60, "ndvi_risk": 0.30, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 28},

    ("Odisha", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.36, "ndvi_risk": 0.18, "ndwi_low": 0.08, "ndwi_high": 0.28, "ndwi_risk": 0.08, "lst_risk": 40},
    ("Odisha", "Monsoon"): {"ndvi_low": 0.33, "ndvi_high": 0.62, "ndvi_risk": 0.33, "ndwi_low": 0.20, "ndwi_high": 0.43, "ndwi_risk": 0.20, "lst_risk": 34},
    ("Odisha", "Winter"): {"ndvi_low": 0.28, "ndvi_high": 0.58, "ndvi_risk": 0.28, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 28},

    ("Jharkhand", "Summer"): {"ndvi_low": 0.18, "ndvi_high": 0.35, "ndvi_risk": 0.18, "ndwi_low": 0.08, "ndwi_high": 0.28, "ndwi_risk": 0.08, "lst_risk": 40},
    ("Jharkhand", "Monsoon"): {"ndvi_low": 0.30, "ndvi_high": 0.60, "ndvi_risk": 0.30, "ndwi_low": 0.20, "ndwi_high": 0.43, "ndwi_risk": 0.20, "lst_risk": 34},
    ("Jharkhand", "Winter"): {"ndvi_low": 0.28, "ndvi_high": 0.57, "ndvi_risk": 0.28, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 28},

    # Northeastern states
    ("Assam", "Summer"): {"ndvi_low": 0.35, "ndvi_high": 0.60, "ndvi_risk": 0.35, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 38},
    ("Assam", "Monsoon"): {"ndvi_low": 0.50, "ndvi_high": 0.70, "ndvi_risk": 0.50, "ndwi_low": 0.35, "ndwi_high": 0.55, "ndwi_risk": 0.35, "lst_risk": 32},
    ("Assam", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.62, "ndvi_risk": 0.40, "ndwi_low": 0.22, "ndwi_high": 0.47, "ndwi_risk": 0.22, "lst_risk": 26},

    ("Arunachal Pradesh", "Summer"): {"ndvi_low": 0.30, "ndvi_high": 0.55, "ndvi_risk": 0.30, "ndwi_low": 0.10, "ndwi_high": 0.35, "ndwi_risk": 0.10, "lst_risk": 38},
    ("Arunachal Pradesh", "Monsoon"): {"ndvi_low": 0.50, "ndvi_high": 0.75, "ndvi_risk": 0.50, "ndwi_low": 0.35, "ndwi_high": 0.60, "ndwi_risk": 0.35, "lst_risk": 32},
    ("Arunachal Pradesh", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.60, "ndvi_risk": 0.40, "ndwi_low": 0.22, "ndwi_high": 0.48, "ndwi_risk": 0.22, "lst_risk": 26},

    ("Nagaland", "Summer"): {"ndvi_low": 0.30, "ndvi_high": 0.55, "ndvi_risk": 0.30, "ndwi_low": 0.10, "ndwi_high": 0.35, "ndwi_risk": 0.10, "lst_risk": 38},
    ("Nagaland", "Monsoon"): {"ndvi_low": 0.50, "ndvi_high": 0.75, "ndvi_risk": 0.50, "ndwi_low": 0.35, "ndwi_high": 0.60, "ndwi_risk": 0.35, "lst_risk": 32},
    ("Nagaland", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.60, "ndvi_risk": 0.40, "ndwi_low": 0.22, "ndwi_high": 0.48, "ndwi_risk": 0.22, "lst_risk": 26},

    ("Manipur", "Summer"): {"ndvi_low": 0.30, "ndvi_high": 0.55, "ndvi_risk": 0.30, "ndwi_low": 0.10, "ndwi_high": 0.35, "ndwi_risk": 0.10, "lst_risk": 38},
    ("Manipur", "Monsoon"): {"ndvi_low": 0.48, "ndvi_high": 0.72, "ndvi_risk": 0.48, "ndwi_low": 0.33, "ndwi_high": 0.58, "ndwi_risk": 0.33, "lst_risk": 32},
    ("Manipur", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.60, "ndvi_risk": 0.40, "ndwi_low": 0.22, "ndwi_high": 0.48, "ndwi_risk": 0.22, "lst_risk": 26},

    ("Mizoram", "Summer"): {"ndvi_low": 0.30, "ndvi_high": 0.55, "ndvi_risk": 0.30, "ndwi_low": 0.10, "ndwi_high": 0.35, "ndwi_risk": 0.10, "lst_risk": 38},
    ("Mizoram", "Monsoon"): {"ndvi_low": 0.50, "ndvi_high": 0.75, "ndvi_risk": 0.50, "ndwi_low": 0.35, "ndwi_high": 0.60, "ndwi_risk": 0.35, "lst_risk": 32},
    ("Mizoram", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.60, "ndvi_risk": 0.40, "ndwi_low": 0.22, "ndwi_high": 0.48, "ndwi_risk": 0.22, "lst_risk": 26},

    ("Tripura", "Summer"): {"ndvi_low": 0.30, "ndvi_high": 0.55, "ndvi_risk": 0.30, "ndwi_low": 0.10, "ndwi_high": 0.38, "ndwi_risk": 0.10, "lst_risk": 38},
    ("Tripura", "Monsoon"): {"ndvi_low": 0.48, "ndvi_high": 0.70, "ndvi_risk": 0.48, "ndwi_low": 0.33, "ndwi_high": 0.60, "ndwi_risk": 0.33, "lst_risk": 32},
    ("Tripura", "Winter"): {"ndvi_low": 0.40, "ndvi_high": 0.58, "ndvi_risk": 0.40, "ndwi_low": 0.25, "ndwi_high": 0.48, "ndwi_risk": 0.25, "lst_risk": 26},

    # Delhi entries added (New Delhi)
    ("Delhi", "Summer"): {"ndvi_low": 0.12, "ndvi_high": 0.30, "ndvi_risk": 0.12, "ndwi_low": -0.05, "ndwi_high": 0.20, "ndwi_risk": -0.05, "lst_risk": 44},
    ("Delhi", "Monsoon"): {"ndvi_low": 0.25, "ndvi_high": 0.55, "ndvi_risk": 0.25, "ndwi_low": 0.15, "ndwi_high": 0.40, "ndwi_risk": 0.15, "lst_risk": 38},
    ("Delhi", "Winter"): {"ndvi_low": 0.22, "ndvi_high": 0.50, "ndvi_risk": 0.22, "ndwi_low": 0.10, "ndwi_high": 0.35, "ndwi_risk": 0.10, "lst_risk": 30},
}

def classify_risk(ndvi, ndwi, lst, state, season):
    th = state_season_thresholds.get((state, season))
    if th is None:
        # fallback thresholds if state-season combination missing
        th = {"ndvi_risk": 0.2, "ndvi_high": 0.5, "ndwi_risk": 0.2, "ndwi_high": 0.5, "lst_risk": 45}
    if ndvi < th["ndvi_risk"] or ndwi < th["ndwi_risk"] or lst > th["lst_risk"]:
        return "High"
    elif (th["ndvi_risk"] <= ndvi < th["ndvi_high"]) or (th["ndwi_risk"] <= ndwi < th["ndwi_high"]) or (th["lst_risk"] - 7 <= lst <= th["lst_risk"]):
        return "Medium"
    else:
        return "Low"

# Apply risk classification
df['Risk_Level'] = df.apply(lambda r: classify_risk(r['NDVI'], r['NDWI'], r['LST'], r['State'], r['season']), axis=1)

X = df[['NDVI', 'NDWI', 'LST']]
y = df['Risk_Level']
le = LabelEncoder()
y_enc = le.fit_transform(y)

# Stratified split
X_train, X_temp, y_train, y_temp = train_test_split(X, y_enc, test_size=0.3, random_state=42, stratify=y_enc)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp)

def augment_noise(X_df, y_arr, copies=2, scale=0.05, seed=42):
    np.random.seed(seed)
    noise_list, y_list = [], []
    for _ in range(copies):
        noise = np.random.normal(0, scale * X_df.std(axis=0), size=X_df.shape)
        noise_list.append(X_df.values + noise)
        y_list.append(y_arr)
    return np.vstack(noise_list), np.hstack(y_list)

X_aug, y_aug = augment_noise(X_train, y_train, copies=2)

X_train_full = np.vstack([X_train, X_aug])
y_train_full = np.hstack([y_train, y_aug])

param_grid = {
    'n_estimators': [100, 200],
    'max_depth': [5, 10, None],
    'min_samples_leaf': [1, 2, 4],
    'max_features': ['sqrt', None]
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
gsearch = GridSearchCV(
    RandomForestClassifier(class_weight='balanced', random_state=42),
    param_grid, cv=cv, scoring='accuracy', n_jobs=-1
)
gsearch.fit(X_train_full, y_train_full)

best = gsearch.best_estimator_

# Validation evaluation
y_val_pred = best.predict(X_val)
val_acc = accuracy_score(y_val, y_val_pred)

# Test evaluation
y_test_pred = best.predict(X_test)
acc = accuracy_score(y_test, y_test_pred)
prec = precision_score(y_test, y_test_pred, average='weighted')
rec = recall_score(y_test, y_test_pred, average='weighted')
f1 = f1_score(y_test, y_test_pred, average='weighted')

print("🚀 Best Hyperparameters:", gsearch.best_params_)
print(f"Validation accuracy: {val_acc:.3f}")
print(f"✅ Test accuracy: {acc:.3f}, precision: {prec:.3f}, recall: {rec:.3f}, F1: {f1:.3f}")

print("\nClassification report:\n", classification_report(y_test, y_test_pred, target_names=le.classes_))

# Plot confusion matrix
cm = confusion_matrix(y_test, y_test_pred, labels=range(len(le.classes_)))
plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=le.classes_, yticklabels=le.classes_, cbar=True)
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.tight_layout()
plt.savefig(CM_PLOT_PATH)
plt.close()

# ROC AUC for multiclass
if len(le.classes_) > 2:
    y_score = best.predict_proba(X_test)
    roc_auc = roc_auc_score(y_test, y_score, multi_class='ovr')
    print("Test ROC‑AUC (OvR):", roc_auc)
    fpr = {}
    tpr = {}
    for i, label in enumerate(le.classes_):
        fpr[i], tpr[i], _ = roc_curve((y_test == i).astype(int), y_score[:, i])
    plt.figure()
    for i, label in enumerate(le.classes_):
        plt.plot(fpr[i], tpr[i], label=f"{label}")
    plt.plot([0, 1], [0, 1], 'k--')
    plt.legend()
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC‑Curves')
    plt.savefig(ROC_PLOT_PATH)
    plt.close()

# Save model and label map
joblib.dump(best, MODEL_PATH)
label_map_save = {i: label for i, label in enumerate(le.classes_)}
joblib.dump(label_map_save, LABEL_MAP_PATH)

print(f"✅ Model saved: {MODEL_PATH}")
print(f"✅ Label map saved: {LABEL_MAP_PATH}")
print(f"📊 Confusion matrix plot: {CM_PLOT_PATH}")
if len(le.classes_) > 2:
    print(f"📊 ROC curves plot: {ROC_PLOT_PATH}")
