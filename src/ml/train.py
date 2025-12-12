"""
ML Training Pipeline
Trains Prophet-based demand forecasting model.
"""

import pandas as pd
import numpy as np
from prophet import Prophet
import joblib
from pathlib import Path
import json
from datetime import datetime


def load_data():
    """Load demand data from raw folder."""
    data_path = Path(__file__).parent.parent.parent / 'data' / 'raw' / 'demand_history.csv'
    df = pd.read_csv(data_path)
    df['date'] = pd.to_datetime(df['date'])
    return df


def prepare_prophet_data(df, sku='SKU-001', region='Region-A'):
    """Prepare data in Prophet format (ds, y)."""
    filtered = df[(df['sku'] == sku) & (df['region'] == region)]
    prophet_df = filtered[['date', 'demand']].rename(columns={'date': 'ds', 'demand': 'y'})
    return prophet_df


def train_model(prophet_df):
    """Train Prophet model."""
    print("Training Prophet model...")
    model = Prophet(
        yearly_seasonality=True,
        weekly_seasonality=True,
        daily_seasonality=False,
        changepoint_prior_scale=0.05
    )
    model.fit(prophet_df)
    print("[OK] Model trained successfully")
    return model


def save_model(model, sku, region):
    """Save trained model."""
    model_dir = Path(__file__).parent.parent.parent / 'models' / 'forecasting'
    model_dir.mkdir(parents=True, exist_ok=True)
    
    model_path = model_dir / f'prophet_{sku}_{region}.pkl'
    joblib.dump(model, model_path)
    print(f"[OK] Model saved to: {model_path}")
    
    # Save metadata
    metadata = {
        'sku': sku,
        'region': region,
        'trained_at': datetime.now().isoformat(),
        'model_type': 'Prophet',
        'training_samples': len(model.history)
    }
    
    metadata_path = model_dir / f'metadata_{sku}_{region}.json'
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)


def main():
    """Main training pipeline."""
    print("=" * 60)
    print("Demand Forecasting Model Training")
    print("=" * 60)
    
    # Load data
    print("\nLoading data...")
    df = load_data()
    print(f"[OK] Loaded {len(df):,} records")
    
    # Train model for SKU-001 in Region-A (demo)
    sku, region = 'SKU-001', 'Region-A'
    print(f"\nTraining model for {sku} in {region}...")
    
    prophet_df = prepare_prophet_data(df, sku, region)
    model = train_model(prophet_df)
    save_model(model, sku, region)
    
    print("\n" + "=" * 60)
    print("Training complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
