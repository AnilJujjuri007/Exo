"""
Configuration settings for the Trend Prediction Model
Edit this file to customize behavior without modifying main.py
"""

# ==================== Model Configuration ====================
MODEL_TYPE = 'random_forest'  # Options: 'random_forest', 'gradient_boosting', 'linear'
LOOKBACK_WINDOW = 10          # Number of historical periods for time series prediction
TEST_SPLIT = 0.2              # Train/test split ratio (0.2 = 80% train, 20% test)
RANDOM_SEED = 42              # For reproducibility

# ==================== Random Forest Parameters ====================
RF_N_ESTIMATORS = 100         # Number of trees
RF_MAX_DEPTH = 10             # Maximum tree depth
RF_MIN_SAMPLES_SPLIT = 2      # Minimum samples required to split

# ==================== Gradient Boosting Parameters ====================
GB_N_ESTIMATORS = 100         # Number of boosting stages
GB_LEARNING_RATE = 0.1        # Learning rate
GB_MAX_DEPTH = 5              # Maximum tree depth

# ==================== Data Configuration ====================
EXCEL_FILE_PATH = 'data/sample_data.xlsx'  # Path to input Excel file
SHEET_NAME = 0                             # Excel sheet name (0 for first sheet)
MISSING_VALUE_METHOD = 'interpolate'       # Options: 'interpolate', 'mean', 'forward_fill'
REMOVE_DUPLICATES = True                   # Remove duplicate rows
ANOMALY_DETECTION = False                  # Enable outlier detection (experimental)

# ==================== Output Configuration ====================
MODEL_SAVE_PATH = 'models/trend_prediction_model.pkl'
METRICS_OUTPUT_PATH = 'predictions/model_metrics.csv'
PREDICTIONS_OUTPUT_PATH = 'predictions/next_predictions.csv'
LOG_FILE_PATH = 'logs/trend_prediction.log'

# ==================== Prediction Configuration ====================
FORECAST_PERIODS = 5          # Number of future periods to predict
MOVING_AVERAGE_WINDOW = 5     # Window size for moving average calculation

# ==================== Logging Configuration ====================
LOG_LEVEL = 'INFO'            # Options: 'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'
LOG_TO_FILE = True            # Enable file logging
LOG_TO_CONSOLE = True         # Enable console logging

# ==================== Advanced Settings ====================
SCALE_DATA = False            # Normalize data before training (usually not needed for RF)
CROSS_VALIDATION_FOLDS = 5    # K-fold cross validation folds
VERBOSE = True                # Print detailed information during execution
SAVE_INTERMEDIATE_RESULTS = True  # Save trend analysis results

# ==================== File Paths ====================
DATA_FOLDER = 'data'
MODELS_FOLDER = 'models'
PREDICTIONS_FOLDER = 'predictions'
LOGS_FOLDER = 'logs'

# ==================== Feature Engineering ====================
CALCULATE_MOVING_AVERAGE = True
CALCULATE_VOLATILITY = True
CALCULATE_MOMENTUM = False    # Calculate rate of change
CALCULATE_RSI = False         # Calculate Relative Strength Index (experimental)

# ==================== Validation ====================
MIN_DATA_POINTS = 50          # Minimum points required for training
MAX_MISSING_PERCENTAGE = 30   # Maximum % of missing values allowed
