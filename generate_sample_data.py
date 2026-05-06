"""
Generate Sample Data Script

Creates a sample Excel file with time series data for testing the prediction model.
Run this script once to generate sample_data.xlsx
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_sample_data(num_points=200, filename='data/sample_data.xlsx'):
    """
    Generate realistic time series data for testing.
    
    Parameters:
    - num_points: Number of data points to generate
    - filename: Output Excel file path
    """
    
    # Create data directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    print(f"Generating {num_points} sample data points...")
    
    # Generate dates
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(num_points)]
    
    # Generate time series data with trend and noise
    np.random.seed(42)
    
    # Create base trend (increasing)
    trend = np.linspace(100, 150, num_points)
    
    # Add seasonality (weekly pattern)
    seasonality = 10 * np.sin(np.arange(num_points) * 2 * np.pi / 7)
    
    # Add random noise
    noise = np.random.normal(0, 5, num_points)
    
    # Combine all components
    values = trend + seasonality + noise
    
    # Create additional features
    categories = np.random.choice(['A', 'B', 'C'], num_points)
    regions = np.random.choice(['North', 'South', 'East', 'West'], num_points)
    
    # Create dataframe
    df = pd.DataFrame({
        'Date': dates,
        'Value': values.round(2),
        'Category': categories,
        'Region': regions,
        'Day_of_Week': [d.strftime('%A') for d in dates],
        'Month': [d.strftime('%B') for d in dates],
    })
    
    # Add some missing values randomly (simulating real-world data)
    missing_indices = np.random.choice(len(df), size=int(0.05 * len(df)), replace=False)
    df.loc[missing_indices, 'Value'] = np.nan
    
    # Add some outliers
    outlier_indices = np.random.choice(len(df), size=5, replace=False)
    df.loc[outlier_indices, 'Value'] *= 1.5
    
    print(f"Generated {len(df)} rows of sample data")
    print(f"\nData Preview:")
    print(df.head(10))
    print(f"\nData Statistics:")
    print(df['Value'].describe())
    print(f"\nMissing values: {df['Value'].isnull().sum()}")
    
    # Save to Excel
    df.to_excel(filename, index=False, sheet_name='Sales')
    print(f"\n✓ Sample data saved to: {filename}")
    
    # Optional: Create a second sheet with different data
    print("\nGenerating second sheet with different data...")
    
    trend2 = np.linspace(50, 80, num_points)
    seasonality2 = 5 * np.sin(np.arange(num_points) * 2 * np.pi / 30)
    noise2 = np.random.normal(0, 3, num_points)
    values2 = trend2 + seasonality2 + noise2
    
    df2 = pd.DataFrame({
        'Date': dates,
        'Price': values2.round(2),
        'Quantity': np.random.randint(10, 100, num_points),
        'Status': np.random.choice(['Completed', 'Pending', 'Cancelled'], num_points),
    })
    
    # Create Excel writer to write multiple sheets
    with pd.ExcelWriter(filename, engine='openpyxl', mode='a', 
                       if_sheet_exists='replace') as writer:
        df.to_excel(writer, sheet_name='Sales', index=False)
        df2.to_excel(writer, sheet_name='Inventory', index=False)
    
    print(f"✓ Added second sheet: 'Inventory'")
    print(f"\nTotal file size: {os.path.getsize(filename) / 1024:.2f} KB")


def main():
    """Main function."""
    print("="*60)
    print("SAMPLE DATA GENERATOR")
    print("="*60)
    
    # Ask user for number of data points
    try:
        num_points = input("\nEnter number of data points to generate (default: 200): ").strip()
        num_points = int(num_points) if num_points else 200
        
        if num_points < 50:
            print("⚠ Warning: Minimum recommended data points is 50")
            confirm = input("Continue anyway? (y/n): ").strip().lower()
            if confirm != 'y':
                print("Aborted.")
                return
    except ValueError:
        print("Invalid input. Using default of 200 points.")
        num_points = 200
    
    # Generate data
    try:
        generate_sample_data(num_points, 'data/sample_data.xlsx')
        print("\n" + "="*60)
        print("✓ Sample data generation completed successfully!")
        print("="*60)
        print("\nYou can now run: python main.py")
        
    except Exception as e:
        print(f"\n✗ Error generating sample data: {str(e)}")


if __name__ == "__main__":
    main()
