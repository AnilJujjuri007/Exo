"""
Example Usage Script - Demonstrates different ways to use the Trend Prediction Model

This script shows:
1. Basic pipeline execution
2. Custom model selection
3. Using different Excel sheets
4. Loading and reusing trained models
5. Batch predictions
"""

import pandas as pd
import numpy as np
from main import DataHandler, TrendAnalyzer, PredictionModel
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ==================== Example 1: Basic Pipeline ====================
def example_basic_pipeline():
    """Run the complete pipeline with default settings."""
    logger.info("\n" + "="*50)
    logger.info("EXAMPLE 1: Basic Pipeline")
    logger.info("="*50)
    
    try:
        # Load data
        handler = DataHandler('data/sample_data.xlsx')
        df = handler.load_data()
        df = handler.clean_data()
        
        # Analyze trends
        numeric_col = df.select_dtypes(include=[np.number]).columns[0]
        analyzer = TrendAnalyzer(df, value_column=numeric_col)
        df_trends = analyzer.calculate_trend()
        comparison = analyzer.compare_trends()
        
        # Train model
        predictor = PredictionModel(model_type='random_forest')
        X, y = predictor.create_features(df, numeric_col, lookback=10)
        
        split_idx = int(len(X) * 0.8)
        X_train, X_test = X[:split_idx], X[split_idx:]
        y_train, y_test = y[:split_idx], y[split_idx:]
        
        metrics = predictor.train(X_train, y_train, X_test, y_test)
        
        logger.info(f"\nMetrics: {metrics}")
        
    except Exception as e:
        logger.error(f"Error in basic pipeline: {str(e)}")


# ==================== Example 2: Custom Model Selection ====================
def example_custom_model():
    """Use different ML models and compare results."""
    logger.info("\n" + "="*50)
    logger.info("EXAMPLE 2: Custom Model Selection")
    logger.info("="*50)
    
    try:
        # Load and prepare data
        handler = DataHandler('data/sample_data.xlsx')
        df = handler.load_data()
        df = handler.clean_data()
        
        numeric_col = df.select_dtypes(include=[np.number]).columns[0]
        
        predictor = PredictionModel()
        X, y = predictor.create_features(df, numeric_col, lookback=10)
        
        split_idx = int(len(X) * 0.8)
        X_train, X_test = X[:split_idx], X[split_idx:]
        y_train, y_test = y[:split_idx], y[split_idx:]
        
        # Try different models
        models = ['random_forest', 'gradient_boosting', 'linear']
        results = {}
        
        for model_type in models:
            logger.info(f"\nTraining {model_type}...")
            predictor = PredictionModel(model_type=model_type)
            metrics = predictor.train(X_train, y_train, X_test, y_test)
            results[model_type] = metrics
            
            logger.info(f"{model_type} - Test R²: {metrics.get('test_r2', 'N/A'):.4f}")
        
        # Find best model
        best_model = max(results.items(), 
                        key=lambda x: x[1].get('test_r2', 0))
        logger.info(f"\nBest model: {best_model[0]} with R² = {best_model[1]['test_r2']:.4f}")
        
    except Exception as e:
        logger.error(f"Error in custom model: {str(e)}")


# ==================== Example 3: Multiple Sheets ====================
def example_multiple_sheets():
    """Load and process data from different Excel sheets."""
    logger.info("\n" + "="*50)
    logger.info("EXAMPLE 3: Processing Multiple Sheets")
    logger.info("="*50)
    
    try:
        # This example shows how to process multiple sheets
        # You need to have multiple sheets in your Excel file
        
        sheets_to_process = [0, 1]  # Sheet indices
        
        for sheet_idx in sheets_to_process:
            logger.info(f"\nProcessing Sheet {sheet_idx}...")
            
            try:
                handler = DataHandler('data/sample_data.xlsx')
                df = handler.load_data(sheet_name=sheet_idx)
                
                logger.info(f"Sheet {sheet_idx} - Rows: {len(df)}, Columns: {df.shape[1]}")
                
            except Exception as e:
                logger.warning(f"Could not load sheet {sheet_idx}: {str(e)}")
    
    except Exception as e:
        logger.error(f"Error in multiple sheets: {str(e)}")


# ==================== Example 4: Load and Reuse Model ====================
def example_load_model():
    """Load a previously trained model and make new predictions."""
    logger.info("\n" + "="*50)
    logger.info("EXAMPLE 4: Load and Reuse Model")
    logger.info("="*50)
    
    try:
        # First, train and save a model
        logger.info("Step 1: Training and saving model...")
        
        handler = DataHandler('data/sample_data.xlsx')
        df = handler.load_data()
        df = handler.clean_data()
        
        numeric_col = df.select_dtypes(include=[np.number]).columns[0]
        
        predictor = PredictionModel(model_type='random_forest')
        X, y = predictor.create_features(df, numeric_col, lookback=10)
        
        split_idx = int(len(X) * 0.8)
        X_train = X[:split_idx]
        y_train = y[:split_idx]
        
        predictor.train(X_train, y_train)
        predictor.save_model('models/example_model.pkl')
        
        logger.info("Model saved to models/example_model.pkl")
        
        # Load the saved model
        logger.info("\nStep 2: Loading the saved model...")
        
        new_predictor = PredictionModel()
        new_predictor.load_model('models/example_model.pkl')
        
        logger.info("Model loaded successfully!")
        
        # Make predictions with loaded model
        logger.info("\nStep 3: Making predictions with loaded model...")
        
        X_test = X[-5:]
        predictions = new_predictor.predict(X_test)
        
        logger.info(f"Predictions: {predictions}")
        
    except Exception as e:
        logger.error(f"Error in load model example: {str(e)}")


# ==================== Example 5: Batch Predictions ====================
def example_batch_predictions():
    """Make predictions for multiple sequences."""
    logger.info("\n" + "="*50)
    logger.info("EXAMPLE 5: Batch Predictions")
    logger.info("="*50)
    
    try:
        # Load data and train model
        handler = DataHandler('data/sample_data.xlsx')
        df = handler.load_data()
        df = handler.clean_data()
        
        numeric_col = df.select_dtypes(include=[np.number]).columns[0]
        
        predictor = PredictionModel(model_type='random_forest')
        X, y = predictor.create_features(df, numeric_col, lookback=10)
        
        split_idx = int(len(X) * 0.8)
        predictor.train(X[:split_idx], y[:split_idx])
        
        # Make batch predictions
        batch_size = 10
        X_batch = X[-batch_size:]
        
        logger.info(f"Making {batch_size} predictions...")
        predictions = predictor.predict(X_batch)
        
        # Create results dataframe
        results_df = pd.DataFrame({
            'Index': range(1, batch_size + 1),
            'Prediction': predictions
        })
        
        logger.info(f"\nBatch Predictions:\n{results_df}")
        
        # Save results
        results_df.to_csv('predictions/batch_predictions.csv', index=False)
        logger.info("Batch predictions saved to predictions/batch_predictions.csv")
        
    except Exception as e:
        logger.error(f"Error in batch predictions: {str(e)}")


# ==================== Example 6: Data Inspection ====================
def example_data_inspection():
    """Detailed inspection of data without training models."""
    logger.info("\n" + "="*50)
    logger.info("EXAMPLE 6: Data Inspection")
    logger.info("="*50)
    
    try:
        handler = DataHandler('data/sample_data.xlsx')
        df = handler.load_data()
        
        logger.info(f"\n=== BASIC INFO ===")
        logger.info(f"Shape: {df.shape}")
        logger.info(f"Columns: {df.columns.tolist()}")
        logger.info(f"Data types:\n{df.dtypes}")
        
        logger.info(f"\n=== MISSING VALUES ===")
        logger.info(f"{df.isnull().sum()}")
        
        logger.info(f"\n=== STATISTICS ===")
        logger.info(f"{df.describe()}")
        
        logger.info(f"\n=== FIRST 5 ROWS ===")
        logger.info(f"{df.head()}")
        
        # Clean and inspect again
        df_clean = handler.clean_data()
        
        logger.info(f"\n=== AFTER CLEANING ===")
        logger.info(f"Shape: {df_clean.shape}")
        logger.info(f"Missing values:\n{df_clean.isnull().sum()}")
        
    except Exception as e:
        logger.error(f"Error in data inspection: {str(e)}")


# ==================== Example 7: Trend Analysis Only ====================
def example_trend_analysis():
    """Perform detailed trend analysis without model training."""
    logger.info("\n" + "="*50)
    logger.info("EXAMPLE 7: Trend Analysis")
    logger.info("="*50)
    
    try:
        handler = DataHandler('data/sample_data.xlsx')
        df = handler.load_data()
        df = handler.clean_data()
        
        numeric_col = df.select_dtypes(include=[np.number]).columns[0]
        
        # Analyze trends
        analyzer = TrendAnalyzer(df, value_column=numeric_col)
        df_trends = analyzer.calculate_trend(window=5)
        comparison = analyzer.compare_trends()
        
        logger.info(f"\nTrend Analysis Results:")
        logger.info(f"Current Mean: {comparison['current_mean']:.2f}")
        logger.info(f"Historical Mean: {comparison['historical_mean']:.2f}")
        logger.info(f"Percent Change: {comparison['percent_change']:.2f}%")
        
        logger.info(f"\nTrend Data Sample:\n{df_trends[['MA_5', 'MA_20', 'Trend', 'Volatility']].tail(10)}")
        
    except Exception as e:
        logger.error(f"Error in trend analysis: {str(e)}")


# ==================== Main Function ====================
def main():
    """Run all examples."""
    logger.info("\n" + "="*70)
    logger.info("TREND PREDICTION MODEL - USAGE EXAMPLES")
    logger.info("="*70)
    
    print("\nSelect an example to run:")
    print("1. Basic Pipeline")
    print("2. Custom Model Selection")
    print("3. Multiple Sheets")
    print("4. Load and Reuse Model")
    print("5. Batch Predictions")
    print("6. Data Inspection")
    print("7. Trend Analysis Only")
    print("8. Run All Examples")
    
    choice = input("\nEnter your choice (1-8): ").strip()
    
    examples = {
        '1': example_basic_pipeline,
        '2': example_custom_model,
        '3': example_multiple_sheets,
        '4': example_load_model,
        '5': example_batch_predictions,
        '6': example_data_inspection,
        '7': example_trend_analysis,
    }
    
    if choice == '8':
        for example_func in examples.values():
            try:
                example_func()
            except Exception as e:
                logger.error(f"Error running example: {str(e)}")
    elif choice in examples:
        examples[choice]()
    else:
        logger.error("Invalid choice!")


if __name__ == "__main__":
    main()
