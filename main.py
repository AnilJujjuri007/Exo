"""
Main script for Excel data retrieval, model training, trend analysis, and prediction.
Uses machine learning to compare data trends and make predictions.
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime
import logging
from sklearn.preprocessing import MinMaxScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import joblib
import warnings

warnings.filterwarnings('ignore')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/trend_prediction.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Create logs directory if not exists
os.makedirs('logs', exist_ok=True)
os.makedirs('models', exist_ok=True)
os.makedirs('predictions', exist_ok=True)


class DataHandler:
    """Handle data loading and preprocessing from Excel files."""
    
    def __init__(self, excel_path):
        self.excel_path = excel_path
        self.df = None
        logger.info(f"Initialized DataHandler with file: {excel_path}")
    
    def load_data(self, sheet_name=0):
        """Load data from Excel file."""
        try:
            self.df = pd.read_excel(self.excel_path, sheet_name=sheet_name)
            logger.info(f"Successfully loaded data from {self.excel_path}")
            logger.info(f"Data shape: {self.df.shape}")
            logger.info(f"Columns: {self.df.columns.tolist()}")
            return self.df
        except FileNotFoundError:
            logger.error(f"Excel file not found: {self.excel_path}")
            raise
        except Exception as e:
            logger.error(f"Error loading Excel file: {str(e)}")
            raise
    
    def inspect_data(self):
        """Display data summary and statistics."""
        if self.df is None:
            logger.error("No data loaded. Call load_data() first.")
            return
        
        logger.info("\n=== DATA INSPECTION ===")
        logger.info(f"\nFirst 5 rows:\n{self.df.head()}")
        logger.info(f"\nData types:\n{self.df.dtypes}")
        logger.info(f"\nBasic statistics:\n{self.df.describe()}")
        logger.info(f"\nMissing values:\n{self.df.isnull().sum()}")
    
    def clean_data(self):
        """Clean and preprocess data."""
        if self.df is None:
            raise ValueError("No data loaded")
        
        initial_shape = self.df.shape
        
        # Remove duplicates
        self.df.drop_duplicates(inplace=True)
        logger.info(f"Removed duplicates: {initial_shape[0] - self.df.shape[0]} rows")
        
        # Handle missing values
        numeric_columns = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_columns:
            missing_count = self.df[col].isnull().sum()
            if missing_count > 0:
                # Fill with interpolation for numeric columns
                self.df[col].interpolate(method='linear', inplace=True)
                self.df[col].fillna(self.df[col].mean(), inplace=True)
                logger.info(f"Filled {missing_count} missing values in {col}")
        
        logger.info("Data cleaning completed")
        return self.df
    
    def get_data(self):
        """Return cleaned dataframe."""
        return self.df


class TrendAnalyzer:
    """Analyze trends in time series data."""
    
    def __init__(self, dataframe, date_column=None, value_column=None):
        self.df = dataframe.copy()
        self.date_column = date_column
        self.value_column = value_column
        self.trend_analysis = {}
        logger.info("Initialized TrendAnalyzer")
    
    def calculate_trend(self, window=5):
        """Calculate moving averages and trends."""
        if self.value_column is None:
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns
            self.value_column = numeric_cols[0]
            logger.info(f"No value column specified. Using first numeric column: {self.value_column}")
        
        # Calculate moving averages
        self.df['MA_5'] = self.df[self.value_column].rolling(window=window).mean()
        self.df['MA_20'] = self.df[self.value_column].rolling(window=20).mean()
        
        # Calculate trend (increasing/decreasing)
        self.df['Trend'] = np.where(
            self.df[self.value_column] > self.df['MA_5'], 'Increasing', 'Decreasing'
        )
        
        # Calculate volatility (standard deviation)
        self.df['Volatility'] = self.df[self.value_column].rolling(window=window).std()
        
        logger.info("Trend analysis completed")
        return self.df
    
    def compare_trends(self):
        """Compare current trend with historical averages."""
        current_mean = self.df[self.value_column].iloc[-10:].mean()
        historical_mean = self.df[self.value_column].mean()
        
        comparison = {
            'current_mean': current_mean,
            'historical_mean': historical_mean,
            'difference': current_mean - historical_mean,
            'percent_change': ((current_mean - historical_mean) / historical_mean) * 100
        }
        
        logger.info(f"\n=== TREND COMPARISON ===")
        logger.info(f"Current Mean (last 10 points): {comparison['current_mean']:.2f}")
        logger.info(f"Historical Mean: {comparison['historical_mean']:.2f}")
        logger.info(f"Difference: {comparison['difference']:.2f}")
        logger.info(f"Percent Change: {comparison['percent_change']:.2f}%")
        
        return comparison
    
    def get_trend_data(self):
        """Return dataframe with trend calculations."""
        return self.df


class PredictionModel:
    """Train and use machine learning models for prediction."""
    
    def __init__(self, model_type='random_forest'):
        self.model_type = model_type
        self.model = None
        self.scaler = MinMaxScaler()
        self.feature_names = None
        logger.info(f"Initialized PredictionModel with type: {model_type}")
    
    def create_features(self, dataframe, target_col, lookback=10):
        """Create features for time series prediction using lookback window."""
        df = dataframe.copy()
        
        # Remove rows with NaN values
        df = df.dropna()
        
        X, y = [], []
        for i in range(len(df) - lookback):
            X.append(df[target_col].iloc[i:i+lookback].values)
            y.append(df[target_col].iloc[i+lookback])
        
        X = np.array(X)
        y = np.array(y)
        
        # Flatten X for sklearn models
        X = X.reshape(X.shape[0], -1)
        
        logger.info(f"Created features: X shape {X.shape}, y shape {y.shape}")
        return X, y
    
    def select_model(self):
        """Select and initialize the model."""
        if self.model_type == 'random_forest':
            self.model = RandomForestRegressor(
                n_estimators=100,
                max_depth=10,
                random_state=42,
                n_jobs=-1
            )
        elif self.model_type == 'gradient_boosting':
            self.model = GradientBoostingRegressor(
                n_estimators=100,
                learning_rate=0.1,
                max_depth=5,
                random_state=42
            )
        elif self.model_type == 'linear':
            self.model = LinearRegression()
        else:
            logger.warning(f"Unknown model type {self.model_type}, using Random Forest")
            self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        
        logger.info(f"Selected model: {self.model_type}")
        return self.model
    
    def train(self, X_train, y_train, X_test=None, y_test=None):
        """Train the model."""
        try:
            self.select_model()
            self.model.fit(X_train, y_train)
            
            train_pred = self.model.predict(X_train)
            train_mse = mean_squared_error(y_train, train_pred)
            train_rmse = np.sqrt(train_mse)
            train_r2 = r2_score(y_train, train_pred)
            
            logger.info(f"\n=== TRAINING METRICS ===")
            logger.info(f"Train RMSE: {train_rmse:.4f}")
            logger.info(f"Train R² Score: {train_r2:.4f}")
            
            if X_test is not None and y_test is not None:
                test_pred = self.model.predict(X_test)
                test_mse = mean_squared_error(y_test, test_pred)
                test_rmse = np.sqrt(test_mse)
                test_r2 = r2_score(y_test, test_pred)
                test_mae = mean_absolute_error(y_test, test_pred)
                
                logger.info(f"\n=== TEST METRICS ===")
                logger.info(f"Test RMSE: {test_rmse:.4f}")
                logger.info(f"Test MAE: {test_mae:.4f}")
                logger.info(f"Test R² Score: {test_r2:.4f}")
                
                return {
                    'train_rmse': train_rmse,
                    'train_r2': train_r2,
                    'test_rmse': test_rmse,
                    'test_mae': test_mae,
                    'test_r2': test_r2
                }
            
            return {
                'train_rmse': train_rmse,
                'train_r2': train_r2
            }
        
        except Exception as e:
            logger.error(f"Error during model training: {str(e)}")
            raise
    
    def predict(self, X):
        """Make predictions."""
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")
        return self.model.predict(X)
    
    def save_model(self, filepath):
        """Save trained model."""
        try:
            joblib.dump(self.model, filepath)
            logger.info(f"Model saved to {filepath}")
        except Exception as e:
            logger.error(f"Error saving model: {str(e)}")
            raise
    
    def load_model(self, filepath):
        """Load pre-trained model."""
        try:
            self.model = joblib.load(filepath)
            logger.info(f"Model loaded from {filepath}")
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            raise


def main():
    """Main execution function."""
    logger.info("=" * 50)
    logger.info("STARTING TREND PREDICTION PIPELINE")
    logger.info("=" * 50)
    
    try:
        # Step 1: Load and inspect data
        logger.info("\n[STEP 1] Loading and inspecting data...")
        excel_file = 'data/sample_data.xlsx'  # Update this path
        
        # Check if file exists
        if not os.path.exists(excel_file):
            logger.error(f"Excel file not found: {excel_file}")
            logger.info("Please create sample_data.xlsx in the 'data' folder")
            return
        
        data_handler = DataHandler(excel_file)
        df = data_handler.load_data()
        data_handler.inspect_data()
        
        # Step 2: Clean data
        logger.info("\n[STEP 2] Cleaning data...")
        df_clean = data_handler.clean_data()
        
        # Step 3: Analyze trends
        logger.info("\n[STEP 3] Analyzing trends...")
        numeric_column = df_clean.select_dtypes(include=[np.number]).columns[0]
        trend_analyzer = TrendAnalyzer(df_clean, value_column=numeric_column)
        df_trends = trend_analyzer.calculate_trend()
        comparison = trend_analyzer.compare_trends()
        
        # Step 4: Train prediction model
        logger.info("\n[STEP 4] Training prediction model...")
        predictor = PredictionModel(model_type='random_forest')
        
        # Create features with lookback window of 10
        X, y = predictor.create_features(df_clean, numeric_column, lookback=10)
        
        # Split data into train and test (80-20 split)
        split_idx = int(len(X) * 0.8)
        X_train, X_test = X[:split_idx], X[split_idx:]
        y_train, y_test = y[:split_idx], y[split_idx:]
        
        # Train model
        metrics = predictor.train(X_train, y_train, X_test, y_test)
        
        # Save model
        model_path = 'models/trend_prediction_model.pkl'
        predictor.save_model(model_path)
        
        # Step 5: Make predictions
        logger.info("\n[STEP 5] Making predictions for next 5 periods...")
        
        # Predict next values
        last_sequence = X[-1].reshape(1, -1)
        predictions = []
        
        for _ in range(5):
            next_pred = predictor.predict(last_sequence)[0]
            predictions.append(next_pred)
            # Update sequence for next prediction
            last_sequence = np.append(last_sequence[0][1:], next_pred)
            last_sequence = last_sequence.reshape(1, -1)
        
        logger.info(f"\nPredicted next 5 values: {predictions}")
        
        # Step 6: Save results
        logger.info("\n[STEP 6] Saving results...")
        results_df = pd.DataFrame({
            'Metric': ['Train RMSE', 'Train R²', 'Test RMSE', 'Test MAE', 'Test R²'],
            'Value': [
                metrics.get('train_rmse'),
                metrics.get('train_r2'),
                metrics.get('test_rmse'),
                metrics.get('test_mae'),
                metrics.get('test_r2')
            ]
        })
        
        results_df.to_csv('predictions/model_metrics.csv', index=False)
        
        # Save predictions
        predictions_df = pd.DataFrame({
            'Period': [f'Period_{i+1}' for i in range(len(predictions))],
            'Predicted_Value': predictions
        })
        predictions_df.to_csv('predictions/next_predictions.csv', index=False)
        
        logger.info(f"Results saved to predictions/model_metrics.csv")
        logger.info(f"Predictions saved to predictions/next_predictions.csv")
        
        logger.info("\n" + "=" * 50)
        logger.info("PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("=" * 50)
        
    except Exception as e:
        logger.error(f"Pipeline failed with error: {str(e)}")
        raise


if __name__ == "__main__":
    main()
