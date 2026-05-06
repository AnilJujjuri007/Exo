# Trend Prediction Model - Excel Data Analysis & ML Pipeline

A Python-based machine learning pipeline that retrieves data from Excel files, trains predictive models, analyzes trends, and makes accurate predictions using scikit-learn and advanced time-series analysis.

## Features

✅ **Excel Data Integration** - Load and process data directly from Excel files  
✅ **Automatic Data Cleaning** - Handles missing values, duplicates, and anomalies  
✅ **Trend Analysis** - Calculates moving averages, trends, and volatility  
✅ **Multiple ML Models** - Random Forest, Gradient Boosting, Linear Regression  
✅ **Time Series Forecasting** - Predict future values based on historical patterns  
✅ **Model Persistence** - Save and load trained models  
✅ **Comprehensive Logging** - Track all operations and results  
✅ **Performance Metrics** - RMSE, MAE, R² Score, and more  

## Project Structure

```
trend_prediction_project/
├── main.py                          # Main pipeline script
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── .gitignore                       # Git ignore file
├── config.py                        # Configuration settings
├── data/
│   └── sample_data.xlsx            # Input Excel file (user provided)
├── models/
│   └── trend_prediction_model.pkl  # Trained model (auto-generated)
├── predictions/
│   ├── model_metrics.csv           # Model performance metrics
│   └── next_predictions.csv        # Future predictions
└── logs/
    └── trend_prediction.log        # Execution logs
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/trend_prediction_project.git
   cd trend_prediction_project
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare your data**
   - Create a `data/` folder if it doesn't exist
   - Place your Excel file as `data/sample_data.xlsx`
   - Ensure your Excel file has numeric columns for trend analysis

## Usage

### Basic Usage

```bash
python main.py
```

### Expected Output

The script will:
1. Load and inspect your Excel data
2. Clean and preprocess the data
3. Analyze trends (moving averages, volatility)
4. Train a machine learning model
5. Generate predictions for next 5 periods
6. Save results to `predictions/` folder

### Sample Output

```
=== DATA INSPECTION ===
Data shape: (100, 3)
Columns: ['Date', 'Value', 'Category']

=== TREND COMPARISON ===
Current Mean (last 10 points): 125.45
Historical Mean: 120.32
Difference: 5.13
Percent Change: 4.26%

=== TRAINING METRICS ===
Train RMSE: 2.34
Train R² Score: 0.92

=== TEST METRICS ===
Test RMSE: 3.12
Test MAE: 2.45
Test R² Score: 0.89

Predicted next 5 values: [128.5, 130.2, 132.1, 133.8, 135.4]
```

## Excel File Format

Your Excel file should have the following structure:

| Date | Value | Category | Notes |
|------|-------|----------|-------|
| 2024-01-01 | 100.5 | A | Sales data |
| 2024-01-02 | 102.3 | A | - |
| 2024-01-03 | 101.8 | B | - |
| ... | ... | ... | ... |

**Requirements:**
- At least one numeric column for prediction
- Data should be chronologically ordered (optional but recommended)
- Minimum 50+ data points for reliable predictions

## Configuration

Edit `config.py` to customize:

```python
# Model settings
MODEL_TYPE = 'random_forest'  # Options: 'random_forest', 'gradient_boosting', 'linear'
LOOKBACK_WINDOW = 10          # Historical periods to use for prediction
TEST_SPLIT = 0.2              # Train/test split ratio

# Data settings
MISSING_VALUE_METHOD = 'interpolate'  # How to handle missing values
ANOMALY_DETECTION = True              # Enable outlier detection

# Logging
LOG_LEVEL = 'INFO'
```

## Model Details

### Available Models

1. **Random Forest** (Default)
   - Best for non-linear relationships
   - Robust to outliers
   - Good generalization

2. **Gradient Boosting**
   - Better for complex patterns
   - Higher accuracy potential
   - Slower training

3. **Linear Regression**
   - Fast and simple
   - Good for linear trends
   - Low computational cost

### Performance Metrics

- **RMSE (Root Mean Squared Error)** - Lower is better
- **MAE (Mean Absolute Error)** - Average prediction error
- **R² Score** - Goodness of fit (0-1, higher is better)

## Advanced Usage

### Load and Use a Trained Model

```python
from main import PredictionModel

# Load existing model
predictor = PredictionModel()
predictor.load_model('models/trend_prediction_model.pkl')

# Make predictions
X_new = [[100, 102, 101, 103, 104, 102, 105, 106, 104, 107]]
predictions = predictor.predict(X_new)
print(predictions)
```

### Custom Data Processing

```python
from main import DataHandler, TrendAnalyzer

# Load data
handler = DataHandler('data/custom_data.xlsx')
df = handler.load_data(sheet_name='Sheet2')
df_clean = handler.clean_data()

# Analyze specific column
analyzer = TrendAnalyzer(df_clean, value_column='Price')
df_trends = analyzer.calculate_trend(window=7)
comparison = analyzer.compare_trends()
```

## Troubleshooting

### Common Issues

1. **FileNotFoundError: Excel file not found**
   - Ensure `data/sample_data.xlsx` exists
   - Check file path is correct

2. **No numeric columns found**
   - Ensure your Excel file has numeric data
   - Check for text-formatted numbers

3. **Model accuracy is low**
   - Increase dataset size
   - Try different model types
   - Check for data quality issues
   - Adjust lookback window

4. **Memory errors**
   - Reduce dataset size
   - Use gradient boosting (more memory efficient)
   - Increase system RAM or reduce batch size

## Output Files

### predictions/model_metrics.csv
Contains model performance metrics:
- Train RMSE, R²
- Test RMSE, MAE, R²

### predictions/next_predictions.csv
Contains predicted values for next periods:
- Period number
- Predicted value

### logs/trend_prediction.log
Complete execution log with timestamps and errors

## Integration with Cognito Labs (Python)

To use this with Cognito Labs Python IDE:

1. Install Cognito Labs IDE from https://cognito.dev
2. Create new project and copy this repository
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python main.py`
5. View logs and predictions in real-time

## GitHub Setup

### Initial Push to GitHub

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Trend prediction ML pipeline"

# Add remote repository
git remote add origin https://github.com/yourusername/trend_prediction_project.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Update and Push Changes

```bash
git add .
git commit -m "Description of changes"
git push origin main
```

## Requirements

- Python 3.8+
- pandas - Data manipulation
- numpy - Numerical computing
- scikit-learn - Machine learning
- openpyxl - Excel file handling
- joblib - Model serialization

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact: your-email@example.com
- Documentation: https://github.com/yourusername/trend_prediction_project/wiki

## Changelog

### Version 1.0.0 (Current)
- ✅ Excel data loading
- ✅ Data cleaning and preprocessing
- ✅ Trend analysis with moving averages
- ✅ Multiple ML models (Random Forest, Gradient Boosting, Linear)
- ✅ Time series forecasting
- ✅ Model persistence (save/load)
- ✅ Comprehensive logging
- ✅ Performance metrics reporting

### Planned Features
- [ ] Web UI dashboard
- [ ] Real-time data streaming
- [ ] Advanced anomaly detection
- [ ] Ensemble model improvements
- [ ] API endpoints for predictions
- [ ] Database integration (PostgreSQL/MongoDB)

## Citation

If you use this project in your research or work, please cite:

```bibtex
@software{trend_prediction,
  title = {Trend Prediction Model - Excel Data Analysis & ML Pipeline},
  author = {Your Name},
  year = {2024},
  url = {https://github.com/yourusername/trend_prediction_project}
}
```

## Disclaimer

This project is for educational and research purposes. Use the predictions at your own risk. Always validate model outputs with domain experts before making critical decisions.

---

**Last Updated:** January 2024  
**Version:** 1.0.0  
**Status:** Active Development
