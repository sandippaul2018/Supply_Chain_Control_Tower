"""
Demand Forecasting Model Training with MLOps Drift Detection
=============================================================
Project: BAT Supply Chain AI Control Tower
Purpose: Train Prophet model and detect model drift from crisis event

Features:
- Prophet time-series forecasting (30-day horizon)
- Drift detection using MAE comparison (recent vs historical)
- Model persistence and forecast artifacts
- Visualization with drift highlighting

Author: ML Engineering Team
Date: December 2025
"""

import pandas as pd
import numpy as np
from prophet import Prophet
import pickle
import json
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')


def ensure_directories():
    """Create necessary directories for outputs."""
    directories = ['models/forecasting', 'data/processed', 'data/visualizations']
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)


def load_and_prepare_data(target_sku='BAT-VUSE-001'):
    """
    Load sales history and prepare for Prophet training.
    
    Args:
        target_sku (str): SKU ID to forecast (default: Vuse Alto Menthol)
    
    Returns:
        pd.DataFrame: Prophet-formatted dataframe with 'ds' and 'y' columns
    """
    print("\n" + "="*70)
    print("DEMAND FORECASTING MODEL TRAINING")
    print("="*70)
    print(f"\n[1/7] Loading data for SKU: {target_sku}...")
    
    # Load sales history
    df_sales = pd.read_csv('data/raw/sales_history.csv')
    
    # Filter for target SKU (Vuse Alto - Menthol Pods)
    df_target = df_sales[df_sales['sku_id'] == target_sku].copy()
    
    print(f"   ✓ Loaded {len(df_target):,} records")
    print(f"   ✓ Date range: {df_target['date'].min()} to {df_target['date'].max()}")
    print(f"   ✓ Product: {df_target['product_name'].iloc[0]}")
    
    # Prepare for Prophet (requires 'ds' and 'y' columns)
    df_prophet = df_target[['date', 'sales_volume']].copy()
    df_prophet.columns = ['ds', 'y']
    df_prophet['ds'] = pd.to_datetime(df_prophet['ds'])
    df_prophet = df_prophet.sort_values('ds').reset_index(drop=True)
    
    return df_prophet, df_target


def calculate_historical_mae(df, lookback_days=90):
    """
    Calculate baseline MAE for historical "normal" period.
    
    This represents model performance before the crisis event.
    We'll use a simple persistence baseline (y_pred = y_lag_7).
    
    Args:
        df (pd.DataFrame): Prophet-formatted data
        lookback_days (int): How far back to calculate baseline (default: 90 days)
    
    Returns:
        float: Historical MAE
    """
    print("\n[2/7] Calculating historical baseline MAE...")
    
    # Get historical period (excluding recent 14 days of crisis)
    end_date = df['ds'].max() - timedelta(days=14)
    start_date = end_date - timedelta(days=lookback_days)
    
    df_historical = df[(df['ds'] >= start_date) & (df['ds'] <= end_date)].copy()
    
    # Simple persistence forecast: y_hat = y_lag_7 (7-day lag)
    df_historical['y_pred'] = df_historical['y'].shift(7)
    df_historical = df_historical.dropna()
    
    # Calculate MAE
    historical_mae = np.mean(np.abs(df_historical['y'] - df_historical['y_pred']))
    
    print(f"   ✓ Historical period: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")
    print(f"   ✓ Baseline MAE (persistence model): {historical_mae:.2f} units/day")
    
    return historical_mae


def calculate_recent_mae(df, recent_days=14):
    """
    Calculate MAE for recent crisis period.
    
    This shows how badly the model performs during the demand spike.
    
    Args:
        df (pd.DataFrame): Prophet-formatted data
        recent_days (int): Recent period to evaluate (default: 14 days)
    
    Returns:
        float: Recent MAE
    """
    print("\n[3/7] Calculating recent period MAE (crisis window)...")
    
    # Get recent period (last 14 days - the spike)
    start_date = df['ds'].max() - timedelta(days=recent_days)
    df_recent = df[df['ds'] >= start_date].copy()
    
    # Same persistence forecast
    df_recent['y_pred'] = df_recent['y'].shift(7)
    df_recent = df_recent.dropna()
    
    # Calculate MAE
    recent_mae = np.mean(np.abs(df_recent['y'] - df_recent['y_pred']))
    
    print(f"   ✓ Recent period: {start_date.strftime('%Y-%m-%d')} to {df['ds'].max().strftime('%Y-%m-%d')}")
    print(f"   ✓ Recent MAE (during spike): {recent_mae:.2f} units/day")
    
    return recent_mae


def detect_drift(historical_mae, recent_mae, threshold=1.5):
    """
    Detect model drift using MAE comparison.
    
    Logic: If recent MAE > threshold * historical MAE, drift detected.
    
    Args:
        historical_mae (float): Baseline MAE
        recent_mae (float): Recent MAE
        threshold (float): Drift threshold multiplier (default: 1.5)
    
    Returns:
        dict: Drift detection results
    """
    print("\n[4/7] Detecting model drift...")
    
    drift_ratio = recent_mae / historical_mae
    drift_detected = drift_ratio > threshold
    
    # Classify drift magnitude
    if drift_ratio > 2.5:
        drift_magnitude = "CRITICAL"
    elif drift_ratio > 2.0:
        drift_magnitude = "High"
    elif drift_ratio > 1.5:
        drift_magnitude = "Medium"
    else:
        drift_magnitude = "Low"
    
    drift_info = {
        'drift_detected': drift_detected,
        'historical_mae': round(historical_mae, 2),
        'current_mae': round(recent_mae, 2),
        'drift_ratio': round(drift_ratio, 2),
        'drift_magnitude': drift_magnitude,
        'threshold': threshold
    }
    
    print(f"   ✓ Drift Ratio: {drift_ratio:.2f}x (Threshold: {threshold}x)")
    print(f"   ✓ Drift Detected: {drift_detected}")
    print(f"   ✓ Drift Magnitude: {drift_magnitude}")
    
    if drift_detected:
        print(f"   ⚠️  MODEL DRIFT ALERT: Recent performance degraded by {((drift_ratio - 1) * 100):.1f}%")
    else:
        print(f"   ✓ Model performance within acceptable range")
    
    return drift_info


def train_prophet_model(df):
    """
    Train Prophet model with crisis-sensitive configuration.
    
    Args:
        df (pd.DataFrame): Prophet-formatted data
    
    Returns:
        Prophet: Trained model
    """
    print("\n[5/7] Training Prophet forecasting model...")
    
    # Initialize Prophet with sensitivity to changepoints
    # changepoint_prior_scale=0.5 makes it more reactive to recent trends
    model = Prophet(
        changepoint_prior_scale=0.5,  # More sensitive to trend changes
        seasonality_mode='multiplicative',  # Multiplicative seasonality
        yearly_seasonality=True,
        weekly_seasonality=True,
        daily_seasonality=False
    )
    
    # Fit model
    print("   → Training in progress (Stan optimizer)...")
    model.fit(df)
    
    print("   ✓ Model training complete")
    print(f"   ✓ Training data points: {len(df)}")
    print(f"   ✓ Changepoint prior scale: 0.5 (crisis-sensitive)")
    
    return model


def generate_forecast(model, periods=30):
    """
    Generate future forecast.
    
    Args:
        model (Prophet): Trained Prophet model
        periods (int): Days to forecast (default: 30)
    
    Returns:
        pd.DataFrame: Forecast dataframe
    """
    print(f"\n[6/7] Generating {periods}-day forecast...")
    
    # Create future dataframe
    future = model.make_future_dataframe(periods=periods)
    
    # Generate forecast
    forecast = model.predict(future)
    
    print(f"   ✓ Forecast generated for {periods} days")
    print(f"   ✓ Forecast range: {forecast['ds'].min().strftime('%Y-%m-%d')} to {forecast['ds'].max().strftime('%Y-%m-%d')}")
    
    # Show next 7 days forecast summary
    next_week = forecast.tail(periods).head(7)[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]
    next_week['ds'] = next_week['ds'].dt.strftime('%Y-%m-%d')
    print("\n   Next 7 Days Forecast:")
    print(next_week.to_string(index=False))
    
    return forecast


def save_artifacts(model, forecast, drift_info, df_original):
    """
    Save all model artifacts and metadata.
    
    Args:
        model (Prophet): Trained model
        forecast (pd.DataFrame): Forecast results
        drift_info (dict): Drift detection results
        df_original (pd.DataFrame): Original training data
    """
    print("\n[7/7] Saving model artifacts...")
    
    # 1. Save trained model
    model_path = 'models/forecasting/prophet_vuse_model.pkl'
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    print(f"   ✓ Model saved: {model_path}")
    
    # 2. Save forecast results
    forecast_path = 'data/processed/forecast_results.csv'
    forecast_output = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].copy()
    forecast_output['ds'] = forecast_output['ds'].dt.strftime('%Y-%m-%d')
    forecast_output.columns = ['date', 'forecast', 'forecast_lower', 'forecast_upper']
    forecast_output.to_csv(forecast_path, index=False)
    print(f"   ✓ Forecast saved: {forecast_path}")
    
    # 3. Save MLOps metrics
    mlops_metrics = {
        'model_status': 'Drift Detected' if drift_info['drift_detected'] else 'Normal',
        'current_mae': drift_info['current_mae'],
        'historical_mae': drift_info['historical_mae'],
        'drift_ratio': drift_info['drift_ratio'],
        'drift_magnitude': drift_info['drift_magnitude'],
        'drift_threshold': drift_info['threshold'],
        'last_training_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'training_data_points': len(df_original),
        'forecast_horizon_days': 30,
        'model_type': 'Prophet',
        'model_config': {
            'changepoint_prior_scale': 0.5,
            'seasonality_mode': 'multiplicative'
        }
    }
    
    mlops_path = 'data/processed/mlops_metrics.json'
    with open(mlops_path, 'w') as f:
        json.dump(mlops_metrics, f, indent=2)
    print(f"   ✓ MLOps metrics saved: {mlops_path}")


def create_visualization(df_original, forecast, drift_info):
    """
    Create comprehensive visualization with drift highlighting.
    
    Args:
        df_original (pd.DataFrame): Original training data
        forecast (pd.DataFrame): Forecast results
        drift_info (dict): Drift detection results
    """
    print("\n[VISUALIZATION] Creating forecast plot with drift highlighting...")
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 8))
    
    # Plot historical data
    ax.plot(df_original['ds'], df_original['y'], 
            'o-', color='#2E86AB', linewidth=2, markersize=3,
            label='Historical Sales', alpha=0.7)
    
    # Plot forecast
    forecast_future = forecast[forecast['ds'] > df_original['ds'].max()]
    ax.plot(forecast_future['ds'], forecast_future['yhat'],
            'o-', color='#06D6A0', linewidth=2, markersize=4,
            label='30-Day Forecast', alpha=0.8)
    
    # Confidence interval
    ax.fill_between(forecast_future['ds'], 
                     forecast_future['yhat_lower'], 
                     forecast_future['yhat_upper'],
                     alpha=0.2, color='#06D6A0', label='Confidence Interval (95%)')
    
    # Highlight drift period (last 14 days) in red
    drift_start = df_original['ds'].max() - timedelta(days=14)
    drift_data = df_original[df_original['ds'] >= drift_start]
    
    if drift_info['drift_detected']:
        # Red shaded area for drift period
        ax.axvspan(drift_start, df_original['ds'].max(), 
                   alpha=0.15, color='red', label='Drift Detected Period')
        
        # Highlight drift period data
        ax.plot(drift_data['ds'], drift_data['y'],
                'o-', color='#EF476F', linewidth=3, markersize=5,
                label='Crisis Period (40% Spike)', alpha=0.9)
    
    # Add vertical line for "today"
    ax.axvline(df_original['ds'].max(), color='black', linestyle='--', 
               linewidth=1.5, alpha=0.5, label='Today')
    
    # Formatting
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax.set_ylabel('Daily Sales Volume (Units)', fontsize=12, fontweight='bold')
    ax.set_title('Vuse Alto Menthol Pods - Demand Forecast with Drift Detection\n' +
                 f'Status: {drift_info["drift_magnitude"]} Drift (MAE: {drift_info["current_mae"]} vs Baseline: {drift_info["historical_mae"]})',
                 fontsize=14, fontweight='bold', pad=20)
    
    # Format x-axis dates
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    plt.xticks(rotation=45, ha='right')
    
    # Grid and legend
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(loc='upper left', fontsize=10, framealpha=0.9)
    
    # Add statistics box
    stats_text = f"""Model Performance:
Historical MAE: {drift_info['historical_mae']:.0f} units
Recent MAE: {drift_info['current_mae']:.0f} units
Drift Ratio: {drift_info['drift_ratio']:.2f}x
Status: {'⚠️ ALERT' if drift_info['drift_detected'] else '✓ Normal'}"""
    
    ax.text(0.98, 0.97, stats_text,
            transform=ax.transAxes,
            fontsize=10,
            verticalalignment='top',
            horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.tight_layout()
    
    # Save plot
    plot_path = 'data/visualizations/forecast_plot.png'
    plt.savefig(plot_path, dpi=150, bbox_inches='tight')
    print(f"   ✓ Visualization saved: {plot_path}")
    
    plt.close()


def print_summary(drift_info):
    """Print execution summary."""
    print("\n" + "="*70)
    print("MODEL TRAINING & DRIFT DETECTION COMPLETE")
    print("="*70)
    
    print("\n📊 Model Artifacts:")
    print("   ✓ models/forecasting/prophet_vuse_model.pkl")
    print("   ✓ data/processed/forecast_results.csv")
    print("   ✓ data/processed/mlops_metrics.json")
    print("   ✓ data/visualizations/forecast_plot.png")
    
    print("\n🎯 Drift Detection Results:")
    print(f"   Status: {'⚠️ DRIFT DETECTED' if drift_info['drift_detected'] else '✓ Normal'}")
    print(f"   Magnitude: {drift_info['drift_magnitude']}")
    print(f"   Historical MAE: {drift_info['historical_mae']} units/day")
    print(f"   Current MAE: {drift_info['current_mae']} units/day")
    print(f"   Drift Ratio: {drift_info['drift_ratio']}x (Threshold: {drift_info['threshold']}x)")
    
    if drift_info['drift_detected']:
        print("\n⚠️  MLOps Alert:")
        print("   - Model performance degraded significantly")
        print("   - Recent demand patterns differ from historical baseline")
        print("   - Recommended actions:")
        print("     1. Retrain model with recent data")
        print("     2. Investigate root cause (competitor recall, promotions, etc.)")
        print("     3. Adjust forecasting parameters for new demand regime")
        print("     4. Update inventory policies to account for volatility")
    
    print("\n" + "="*70)
    print("Ready for dashboard integration! 🚀")
    print("="*70 + "\n")


def main():
    """Main execution function."""
    # Ensure output directories exist
    ensure_directories()
    
    # Load and prepare data
    df_prophet, df_original = load_and_prepare_data(target_sku='BAT-VUSE-001')
    
    # Calculate baseline and recent MAE for drift detection
    historical_mae = calculate_historical_mae(df_prophet, lookback_days=90)
    recent_mae = calculate_recent_mae(df_prophet, recent_days=14)
    
    # Detect drift
    drift_info = detect_drift(historical_mae, recent_mae, threshold=1.5)
    
    # Train Prophet model
    model = train_prophet_model(df_prophet)
    
    # Generate forecast
    forecast = generate_forecast(model, periods=30)
    
    # Save all artifacts
    save_artifacts(model, forecast, drift_info, df_prophet)
    
    # Create visualization
    create_visualization(df_prophet, forecast, drift_info)
    
    # Print summary
    print_summary(drift_info)


if __name__ == "__main__":
    main()
