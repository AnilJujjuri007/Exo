# Quick Start Guide - Trend Prediction Model

Get up and running in 5 minutes!

## Step 1: Prerequisites (2 minutes)

Make sure you have:
- Python 3.8 or higher installed
- pip (comes with Python)

Check your Python version:
```bash
python --version
```

## Step 2: Clone or Download Project (1 minute)

### Option A: Clone from GitHub
```bash
git clone https://github.com/yourusername/trend_prediction_project.git
cd trend_prediction_project
```

### Option B: Download ZIP
1. Download the ZIP file from GitHub
2. Extract it to a folder
3. Open terminal/command prompt in that folder

## Step 3: Install Dependencies (1 minute)

```bash
# Windows
pip install -r requirements.txt

# macOS/Linux
pip3 install -r requirements.txt
```

## Step 4: Generate Sample Data (30 seconds)

```bash
python generate_sample_data.py
```

Press Enter to use default (200 data points), or type a number.

This creates `data/sample_data.xlsx` with test data.

## Step 5: Run the Pipeline (30 seconds)

```bash
python main.py
```

Watch the magic happen! You should see:
- Data loading
- Trend analysis
- Model training
- Predictions

## What Happens Next?

The script creates:
- `logs/trend_prediction.log` - Detailed log file
- `models/trend_prediction_model.pkl` - Trained model
- `predictions/model_metrics.csv` - Performance metrics
- `predictions/next_predictions.csv` - Future predictions

## Expected Output

```
=== DATA INSPECTION ===
Data shape: (200, 6)
Columns: ['Date', 'Value', 'Category', 'Region', 'Day_of_Week', 'Month']

=== TREND COMPARISON ===
Current Mean (last 10 points): 145.32
Historical Mean: 125.15
Difference: 20.17
Percent Change: 16.11%

=== TRAINING METRICS ===
Train RMSE: 3.45
Train R² Score: 0.89

=== TEST METRICS ===
Test RMSE: 4.12
Test MAE: 3.28
Test R² Score: 0.87

Predicted next 5 values: [152.3, 155.2, 157.8, 160.1, 162.5]

PIPELINE COMPLETED SUCCESSFULLY
```

## Use Your Own Data

Replace `data/sample_data.xlsx` with your own Excel file:

1. Your Excel file needs at least one numeric column
2. Optional: Add a Date column for better insights
3. Update `main.py` line 187 if your file has a different name

Example Excel format:
```
Date       | Value | Category
2024-01-01 | 100.5 | A
2024-01-02 | 102.3 | B
2024-01-03 | 101.8 | A
```

## Try the Examples

Explore different features:

```bash
python examples.py
```

Choose from menu:
1. Basic Pipeline
2. Compare Multiple Models
3. Process Multiple Sheets
4. Load and Reuse Models
5. Make Batch Predictions
6. Inspect Data
7. Trend Analysis Only

## Customize Settings

Edit `config.py` to change:
- Model type (Random Forest, Gradient Boosting, Linear)
- Lookback window (how many periods to use for prediction)
- Data paths
- Output formats

```python
# Example: Use Gradient Boosting instead
MODEL_TYPE = 'gradient_boosting'

# Example: Use 15-day lookback window
LOOKBACK_WINDOW = 15
```

## Troubleshooting

### Issue: "Excel file not found"
**Solution:** Run `python generate_sample_data.py` first

### Issue: "No numeric columns found"
**Solution:** Ensure your Excel file has numeric columns. Try the sample data first.

### Issue: Low model accuracy
**Solutions:**
- Use more data (100+ points)
- Try different model types: `gradient_boosting` or `linear`
- Check data quality for anomalies

### Issue: Memory error
**Solution:** Use smaller dataset or try `linear` model type

## Using with Cognito Labs

1. Install Cognito Labs: https://cognito.dev
2. Create new Cognito project
3. Copy this code into Cognito Labs
4. Click "Run" to execute

Cognito Labs offers:
- Web-based IDE
- No installation needed
- Real-time debugging
- Cloud execution

## Next Steps

1. **Learn:** Read the full [README.md](README.md)
2. **Experiment:** Modify parameters in `config.py`
3. **Integrate:** Add your own Excel files
4. **Deploy:** Use the trained models in production
5. **Extend:** Add more features (e.g., database storage, web API)

## Common Tasks

### Make predictions with existing model
```python
from main import PredictionModel
model = PredictionModel()
model.load_model('models/trend_prediction_model.pkl')
predictions = model.predict(your_data)
```

### Process new Excel sheet
```python
from main import DataHandler
handler = DataHandler('data/new_data.xlsx')
df = handler.load_data(sheet_name='Sheet2')
df_clean = handler.clean_data()
```

### Get detailed metrics
```python
# Check predictions/model_metrics.csv
import pandas as pd
metrics = pd.read_csv('predictions/model_metrics.csv')
print(metrics)
```

## Getting Help

- 📖 Read [README.md](README.md) for detailed docs
- 🔧 Check [config.py](config.py) for all options
- 💡 See [examples.py](examples.py) for code samples
- 🐛 Open an issue on GitHub for bugs

## Performance Tips

- **Faster execution:** Use `linear` model type
- **Better accuracy:** Use `gradient_boosting` (slower)
- **Balanced:** Use `random_forest` (default)
- **Large datasets:** Reduce `LOOKBACK_WINDOW` in config.py

## System Requirements

| Component | Requirement |
|-----------|------------|
| Python | 3.8+ |
| RAM | 2GB minimum |
| Disk Space | 100MB |
| Network | None (offline ready) |

## You're Ready! 🚀

Now you have:
✅ Python ML pipeline for trend prediction  
✅ Excel data integration  
✅ Trained predictive models  
✅ Comprehensive logging  
✅ Ready for GitHub  

Happy predicting! 📊

---

**Need more help?** Check the full README.md or open an issue on GitHub.
