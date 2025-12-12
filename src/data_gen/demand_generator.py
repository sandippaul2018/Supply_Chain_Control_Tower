"""
Demand Generator - Synthetic Time Series Data Generation
Generates realistic daily demand data for multiple SKUs across regions.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
from pathlib import Path


def generate_demand_data(
    n_skus=10,
    n_regions=3,
    start_date='2022-01-01',
    periods=730,  # 2 years
    random_state=42
):
    """
    Generate synthetic demand time-series data.
    
    Features:
    - Trend: Gradual growth over time
    - Seasonality: Weekly and monthly patterns
    - Random noise: Realistic variance
    - Special events: Promotions, holidays
    """
    np.random.seed(random_state)
    
    dates = pd.date_range(start=start_date, periods=periods, freq='D')
    skus = [f'SKU-{str(i+1).zfill(3)}' for i in range(n_skus)]
    regions = [f'Region-{chr(65+i)}' for i in range(n_regions)]  # A, B, C
    
    data = []
    
    for sku_idx, sku in enumerate(skus):
        for region_idx, region in enumerate(regions):
            # Base demand varies by SKU and region
            base_demand = 100 + (sku_idx * 50) + (region_idx * 30)
            
            for date_idx, date in enumerate(dates):
                # Trend: 5% annual growth
                trend = base_demand * (1 + 0.05 * (date_idx / 365))
                
                # Weekly seasonality (weekends lower)
                day_of_week = date.dayofweek
                weekly_factor = 1.2 if day_of_week < 5 else 0.7
                
                # Monthly seasonality (end-of-month spike)
                day_of_month = date.day
                monthly_factor = 1.3 if day_of_month > 25 else 1.0
                
                # Random noise (15% std dev)
                noise = np.random.normal(1.0, 0.15)
                
                # Special events (random promotions)
                promo_event = np.random.random() < 0.05  # 5% chance
                promo_factor = 1.8 if promo_event else 1.0
                
                # Calculate final demand
                demand = trend * weekly_factor * monthly_factor * noise * promo_factor
                demand = max(0, int(demand))  # Ensure non-negative
                
                data.append({
                    'date': date,
                    'sku': sku,
                    'region': region,
                    'demand': demand,
                    'is_promo': promo_event,
                    'day_of_week': day_of_week,
                    'day_of_month': day_of_month
                })
    
    df = pd.DataFrame(data)
    return df


def main():
    """Generate and save demand data."""
    print("=" * 60)
    print("Supply Chain Demand Data Generation")
    print("=" * 60)
    
    # Create output directories
    raw_dir = Path(__file__).parent.parent.parent / 'data' / 'raw'
    raw_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate data
    print("\nGenerating demand time-series data...")
    df = generate_demand_data(
        n_skus=10,
        n_regions=3,
        start_date='2022-01-01',
        periods=730,
        random_state=42
    )
    
    # Save to CSV
    output_path = raw_dir / 'demand_history.csv'
    df.to_csv(output_path, index=False)
    print(f"[OK] Data saved to: {output_path}")
    
    # Summary stats
    print("\n" + "=" * 60)
    print("Dataset Summary")
    print("=" * 60)
    print(f"Total records: {len(df):,}")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"SKUs: {df['sku'].nunique()}")
    print(f"Regions: {df['region'].nunique()}")
    print(f"\nDemand Statistics:")
    print(df['demand'].describe())
    
    # Save metadata
    metadata = {
        'generated_at': datetime.now().isoformat(),
        'total_records': len(df),
        'n_skus': df['sku'].nunique(),
        'n_regions': df['region'].nunique(),
        'date_range': {
            'start': df['date'].min().isoformat(),
            'end': df['date'].max().isoformat()
        },
        'demand_stats': {
            'mean': float(df['demand'].mean()),
            'std': float(df['demand'].std()),
            'min': int(df['demand'].min()),
            'max': int(df['demand'].max())
        }
    }
    
    metadata_path = raw_dir / 'metadata.json'
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)
    print(f"[OK] Metadata saved to: {metadata_path}")
    
    print("\n" + "=" * 60)
    print("Data generation complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
