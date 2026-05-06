# PROJECT STRUCTURE & ARCHITECTURE

## Directory Layout

```
trend_prediction_project/
│
├── 📄 MAIN EXECUTABLE FILES
│   ├── main.py                      # Main pipeline - execute this!
│   ├── generate_sample_data.py     # Generate test data
│   └── examples.py                 # Usage examples & tutorials
│
├── ⚙️ CONFIGURATION & SETUP
│   ├── config.py                   # All customizable settings
│   ├── requirements.txt            # Python dependencies
│   └── .gitignore                  # Git ignore file
│
├── 📚 DOCUMENTATION
│   ├── README.md                   # Full documentation
│   ├── QUICKSTART.md              # 5-minute quick start
│   ├── GITHUB_SETUP.md            # GitHub setup guide
│   └── ARCHITECTURE.md            # This file
│
├── 📁 RUNTIME FOLDERS (auto-created)
│   ├── data/                       # Input Excel files
│   │   └── sample_data.xlsx       # Sample data (run generate_sample_data.py)
│   │
│   ├── models/                     # Trained ML models
│   │   └── trend_prediction_model.pkl
│   │
│   ├── predictions/                # Output predictions & metrics
│   │   ├── model_metrics.csv
│   │   └── next_predictions.csv
│   │
│   └── logs/                       # Execution logs
│       └── trend_prediction.log
│
└── .git/                           # Git repository (after git init)
```

## File Descriptions

### Executable Files

#### `main.py` (Primary Entry Point)
**Purpose:** Run the complete trend prediction pipeline

**What it does:**
1. Loads Excel data using `DataHandler`
2. Cleans and preprocesses data
3. Analyzes trends using `TrendAnalyzer`
4. Trains ML model using `PredictionModel`
5. Makes predictions for next 5 periods
6. Saves model and results

**Classes:**
- `DataHandler` - Excel loading and data cleaning
- `TrendAnalyzer` - Trend calculation and comparison
- `PredictionModel` - ML training and prediction

**Run:** `python main.py`

#### `generate_sample_data.py`
**Purpose:** Create realistic sample Excel data for testing

**Generates:**
- 200 data points (customizable)
- Trend + seasonality + noise
- Multiple sheets (Sales, Inventory)
- Missing values and outliers (realistic)

**Output:** `data/sample_data.xlsx`

**Run:** `python generate_sample_data.py`

#### `examples.py`
**Purpose:** Demonstrate different use cases

**7 Examples:**
1. Basic pipeline execution
2. Compare multiple models
3. Process multiple sheets
4. Load and reuse trained models
5. Make batch predictions
6. Data inspection
7. Trend analysis only

**Run:** `python examples.py` (interactive menu)

### Configuration

#### `config.py`
**Purpose:** Central configuration - customize without editing code

**Settings:**
```python
# Model selection
MODEL_TYPE = 'random_forest'  # or 'gradient_boosting', 'linear'

# Feature engineering
LOOKBACK_WINDOW = 10          # Time periods for features
TEST_SPLIT = 0.2              # 80% train, 20% test

# Data handling
EXCEL_FILE_PATH = 'data/sample_data.xlsx'
MISSING_VALUE_METHOD = 'interpolate'

# Output paths
MODEL_SAVE_PATH = 'models/trend_prediction_model.pkl'
METRICS_OUTPUT_PATH = 'predictions/model_metrics.csv'
```

**No changes needed to main.py** when using this file!

#### `requirements.txt`
**Purpose:** List all Python package dependencies

**Install:** `pip install -r requirements.txt`

**Packages:**
- pandas - Data manipulation
- numpy - Numerical computing
- scikit-learn - ML algorithms
- openpyxl - Excel handling
- matplotlib, seaborn - Visualization (optional)

### Documentation

#### `README.md`
Comprehensive guide with:
- Project overview
- Installation instructions
- Usage examples
- Model details
- Troubleshooting
- Contributing guidelines

#### `QUICKSTART.md`
5-minute setup guide:
- Step-by-step installation
- Running your first prediction
- Using your own data
- Customization

#### `GITHUB_SETUP.md`
Complete GitHub integration:
- Create GitHub repository
- Push code to GitHub
- Collaboration workflow
- CI/CD setup

## Data Flow Architecture

```
INPUTS
  │
  ├─→ Excel Files (data/sample_data.xlsx)
  │
PROCESSING
  │
  ├─→ DataHandler
  │   ├─ Load Excel
  │   ├─ Clean data
  │   └─ Inspect statistics
  │
  ├─→ TrendAnalyzer
  │   ├─ Moving averages
  │   ├─ Trend calculation
  │   ├─ Volatility analysis
  │   └─ Trend comparison
  │
  ├─→ PredictionModel
  │   ├─ Feature engineering
  │   ├─ Model selection
  │   ├─ Training
  │   └─ Predictions
  │
OUTPUTS
  │
  ├─→ Models (models/trend_prediction_model.pkl)
  ├─→ Metrics (predictions/model_metrics.csv)
  ├─→ Predictions (predictions/next_predictions.csv)
  └─→ Logs (logs/trend_prediction.log)
```

## Class Architecture

### DataHandler
```
DataHandler
├── __init__(excel_path)
├── load_data(sheet_name)        # Load Excel file
├── inspect_data()               # Show statistics
├── clean_data()                 # Handle missing values, duplicates
└── get_data()                   # Return cleaned dataframe
```

### TrendAnalyzer
```
TrendAnalyzer
├── __init__(dataframe, date_column, value_column)
├── calculate_trend(window)      # Moving averages, trend, volatility
├── compare_trends()             # Compare current vs historical
└── get_trend_data()             # Return dataframe with trends
```

### PredictionModel
```
PredictionModel
├── __init__(model_type)
├── create_features(df, target, lookback)  # Create training features
├── select_model()                         # Initialize ML model
├── train(X_train, y_train, X_test, y_test)  # Train model
├── predict(X)                             # Make predictions
├── save_model(filepath)                   # Save trained model
└── load_model(filepath)                   # Load pre-trained model
```

## Data Processing Pipeline

### Step 1: Data Loading
```python
handler = DataHandler('data/sample_data.xlsx')
df = handler.load_data()  # Returns pandas DataFrame
```

**Input:** Excel file  
**Output:** DataFrame with all columns

### Step 2: Data Cleaning
```python
df_clean = handler.clean_data()
```

**Handles:**
- Duplicate rows
- Missing values (interpolation)
- Data type conversion
- Outlier flagging

### Step 3: Feature Engineering
```python
analyzer = TrendAnalyzer(df_clean, value_column='Price')
df_trends = analyzer.calculate_trend(window=5)
```

**Creates:**
- Moving averages (5-day, 20-day)
- Trend direction (Increasing/Decreasing)
- Volatility (standard deviation)
- Momentum (optional)

### Step 4: Model Training
```python
predictor = PredictionModel('random_forest')
X, y = predictor.create_features(df, 'Price', lookback=10)
metrics = predictor.train(X_train, y_train, X_test, y_test)
```

**Creates:**
- Feature sequences (10-period lookback)
- Train/test split (80/20)
- Trains Random Forest model
- Calculates performance metrics

### Step 5: Prediction
```python
next_predictions = predictor.predict(X_test)
```

**Outputs:**
- Predicted values
- Model accuracy metrics
- Performance graphs (optional)

## Model Types Comparison

### Random Forest (Default)
```
Pros: Robust, good generalization, fast
Cons: Less interpretable
Best for: Non-linear relationships
Parameters: n_estimators=100, max_depth=10
```

### Gradient Boosting
```
Pros: High accuracy, handles complex patterns
Cons: Slower training, risk of overfitting
Best for: Complex patterns
Parameters: n_estimators=100, learning_rate=0.1
```

### Linear Regression
```
Pros: Fast, simple, interpretable
Cons: Only for linear trends
Best for: Simple trending data
Parameters: None (simple model)
```

## Configuration Hierarchy

Settings are loaded in this order (later overrides earlier):

1. Defaults in main.py
2. Settings in config.py
3. Command-line arguments (if added)

Most users only need to edit `config.py`.

## Performance Metrics

Model outputs these metrics:

```
Train Metrics:
- RMSE (Root Mean Squared Error)
- R² Score (Coefficient of determination)

Test Metrics:
- RMSE
- MAE (Mean Absolute Error)
- R² Score

Trend Metrics:
- Current Mean
- Historical Mean
- Percent Change
```

## Output Files Format

### model_metrics.csv
```
Metric,Value
Train RMSE,2.34
Train R²,0.92
Test RMSE,3.12
Test MAE,2.45
Test R²,0.89
```

### next_predictions.csv
```
Period,Predicted_Value
Period_1,128.5
Period_2,130.2
Period_3,132.1
Period_4,133.8
Period_5,135.4
```

### trend_prediction.log
```
2024-01-15 10:30:45 - INFO - Started Trend Prediction Pipeline
2024-01-15 10:30:46 - INFO - Loaded data: 200 rows, 6 columns
2024-01-15 10:30:47 - INFO - Data cleaning completed
...
```

## Extension Points

### Add Custom Model
```python
# In main.py, add to select_model():
elif self.model_type == 'xgboost':
    self.model = XGBRegressor(...)
```

### Add Custom Features
```python
# In TrendAnalyzer.calculate_trend():
self.df['RSI'] = calculate_rsi(self.df[self.value_column])
self.df['MACD'] = calculate_macd(self.df[self.value_column])
```

### Add Database Storage
```python
# Save predictions to database
import sqlalchemy
engine = sqlalchemy.create_engine('postgresql://...')
df_predictions.to_sql('predictions', engine)
```

### Add Web API
```python
# Use Flask or FastAPI
from flask import Flask, request
app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    predictions = model.predict(data)
    return {'predictions': predictions.tolist()}
```

## Dependencies

```
pandas 2.1.4        # Data manipulation
numpy 1.24.3        # Numerical computing
scikit-learn 1.3.2  # Machine learning
openpyxl 3.10.10    # Excel reading
joblib 1.3.2        # Model serialization
matplotlib 3.8.2    # Plotting (optional)
seaborn 0.13.0      # Visualization (optional)
```

## System Resources

| Operation | Memory | CPU | Time |
|-----------|--------|-----|------|
| Load 200 rows | ~50MB | Low | <1s |
| Clean data | ~50MB | Low | <1s |
| Train model | ~200MB | Medium | 2-5s |
| Predict (100 samples) | ~100MB | Medium | <1s |
| Total pipeline | ~200MB | Medium | 5-10s |

## Git Workflow

```
1. Initialize repo
   git init
   
2. Configure remote
   git remote add origin https://github.com/.../repo.git
   
3. Make changes
   # Edit files
   
4. Stage changes
   git add .
   
5. Commit
   git commit -m "description"
   
6. Push to GitHub
   git push origin main
```

## Deployment Options

### Local Python
```bash
python main.py
```

### Cognito Labs (Cloud IDE)
- No installation needed
- Browser-based
- Real-time debugging

### Docker
```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

### Cloud (AWS Lambda, Google Cloud, etc.)
```python
# Wrap prediction in cloud function
def predict_trends(event, context):
    predictor = load_model()
    predictions = predictor.predict(event['data'])
    return {'predictions': predictions}
```

## Maintenance

### Regular Updates
```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Update code from GitHub
git pull origin main
```

### Monitoring
- Check `logs/trend_prediction.log` for errors
- Review `predictions/model_metrics.csv` for accuracy
- Compare `next_predictions.csv` with actual values

### Retraining
Retrain model monthly or when:
- Accuracy drops below threshold
- Data pattern changes significantly
- New data is available

## Next Steps for Developers

1. **Understand** - Read through main.py line by line
2. **Experiment** - Run examples.py with different settings
3. **Customize** - Modify config.py for your use case
4. **Extend** - Add features in TrendAnalyzer or PredictionModel
5. **Deploy** - Use trained model in production
6. **Monitor** - Track performance over time

---

**Questions?** Check README.md or QUICKSTART.md
