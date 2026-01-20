"""Central configuration for the fraud detection system."""
from pathlib import Path
from typing import Dict, Any
import os
from dotenv import load_dotenv

load_dotenv()

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "artifacts" / "processed"
MODELS_DIR = PROJECT_ROOT / "artifacts" / "models"
REPORTS_DIR = PROJECT_ROOT / "artifacts" / "reports"

# Create directories
for dir_path in [RAW_DATA_DIR, PROCESSED_DATA_DIR, MODELS_DIR, REPORTS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Data
DATASET_URL = "https://storage.googleapis.com/kaggle-data-sets/..."  # Update with actual
RANDOM_STATE = 42
TEST_SIZE = 0.15
VAL_SIZE = 0.15

# Model
FRAUD_THRESHOLD = 0.5
SCALE_POS_WEIGHT = 28  # Approximate for 3.5% fraud rate

# API
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
MODEL_VERSION = "v1.0.0"

# Redis
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
CACHE_TTL = 3600  # 1 hour

# Monitoring
ENABLE_MONITORING = os.getenv("ENABLE_MONITORING", "true").lower() == "true"
PROMETHEUS_PORT = int(os.getenv("PROMETHEUS_PORT", 9090))

# XGBoost default params
XGBOOST_PARAMS: Dict[str, Any] = {
    'max_depth': 6,
    'learning_rate': 0.05,
    'n_estimators': 500,
    'scale_pos_weight': SCALE_POS_WEIGHT,
    'subsample': 0.8,
    'colsample_bytree': 0.8,
    'gamma': 0.1,
    'min_child_weight': 1,
    'random_state': RANDOM_STATE,
    'n_jobs': -1,
    'tree_method': 'hist'
}

# Feature engineering
VELOCITY_WINDOWS = [1, 24]  # hours
CATEGORICAL_FEATURES = ['ProductCD', 'card4', 'card6', 'P_emaildomain', 'R_emaildomain']
HIGH_CARDINALITY_THRESHOLD = 50
