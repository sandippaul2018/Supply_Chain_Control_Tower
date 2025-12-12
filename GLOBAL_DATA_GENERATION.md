# Global Multi-Region Data Generation - Documentation

## Overview

The `generate_synthetic_data.py` script now supports **global multi-region supply chain simulation** with configurable crisis scenarios across different geographic regions and suppliers.

## New Features

### 1. Multi-Region Supplier Network

```python
SUPPLIER_NETWORK = {
    "Europe": {
        "Primary": "Pol-Tech (Poland)",
        "Backup": "Ankara Mfg (Turkey)",
        "Base_Volume": 1200,  # units/day
        "Seasonality_Peak": [6, 7, 8, 12],  # Summer + December
        "Growth_Rate": 0.05  # 5% annual growth
    },
    "North America": {
        "Primary": "Mexico Assembly (Monterrey)",
        "Backup": "Shenzhen Vapes (China)",
        "Base_Volume": 2500,  # units/day
        "Seasonality_Peak": [11, 12],  # Thanksgiving + Christmas
        "Growth_Rate": 0.08  # 8% annual growth
    }
}
```

**Key Features:**
- **4 Suppliers** across 2 regions
- **Primary/Backup** architecture for resilience
- **Region-specific** seasonality patterns
- **Different cost structures** per supplier

### 2. Main Function: `generate_global_data()`

```python
generate_global_data(
    spike_region=None,        # Which region to spike ("Europe" or "North America")
    spike_magnitude=1.0,      # Demand multiplier (1.0 = normal, 2.0 = double)
    impacted_supplier=None    # Specific supplier to mark as Force Majeure
)
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `spike_region` | str | `None` | Region to apply demand spike. Options: `"Europe"`, `"North America"`, `None` (no spike) |
| `spike_magnitude` | float | `1.0` | Demand multiplier. `1.0` = normal, `1.5` = 50% increase, `1.73` = 73% increase |
| `impacted_supplier` | str | `None` | Supplier to mark as Force Majeure. Must match exact name from `SUPPLIER_NETWORK` |

#### Returns

```python
{
    "current_file": "data/global_sales_current.csv",
    "baseline_file": "data/global_sales_baseline.csv",
    "status_file": "data/global_supplier_status.json",
    "total_records": 1464,
    "regions": 2,
    "suppliers": 4,
    "spike_region": "Europe",
    "spike_magnitude": 1.73
}
```

### 3. Generated Files

#### `data/global_sales_current.csv`

Contains 1 year (365 days) of daily sales data for all 4 suppliers.

**Structure:**
```csv
Date,Region,Supplier,Type,Sales_Volume,Inventory_Level
2024-12-12 17:04:34.323079,Europe,Pol-Tech (Poland),Primary,1425,5957
2024-12-13 17:04:34.323079,Europe,Pol-Tech (Poland),Primary,1696,5906
...
```

**Columns:**
- `Date`: Timestamp of sales record
- `Region`: Geographic region (Europe or North America)
- `Supplier`: Supplier name
- `Type`: Primary or Backup
- `Sales_Volume`: Units sold that day
- `Inventory_Level`: Current inventory (rolling calculation)

**Total Records:** 1,464 (366 days × 4 suppliers)

#### `data/global_sales_baseline.csv`

Identical structure to `current`, but represents "normal operations" state.

**Purpose:**
- Baseline for comparison
- Reset point after testing crisis scenarios
- Created only on first run (not overwritten)

#### `data/global_supplier_status.json`

Comprehensive status tracking for all suppliers.

**Structure:**
```json
{
    "generated_timestamp": "2025-12-12T17:04:34.509578",
    "scenario": {
        "spike_region": "Europe",
        "spike_magnitude": 1.73,
        "spike_percentage": 73.0,
        "impacted_supplier": "Pol-Tech (Poland)"
    },
    "suppliers": {
        "Pol-Tech (Poland)": {
            "Region": "Europe",
            "Type": "Primary",
            "Status": "Force Majeure",
            "Risk_Level": "Critical",
            "Base_Volume": 1200,
            "Current_Capacity": 0,
            "Lead_Time_Days": 7,
            "Cost_Per_Unit_USD": 2.45
        },
        "Ankara Mfg (Turkey)": {
            "Region": "Europe",
            "Type": "Backup",
            "Status": "Activated",
            "Risk_Level": "Low",
            "Base_Volume": 720,
            "Current_Capacity": 720,
            "Lead_Time_Days": 5,
            "Cost_Per_Unit_USD": 2.82
        },
        ...
    },
    "summary": {
        "total_suppliers": 4,
        "critical_suppliers": 1,
        "activated_backups": 1,
        "regions_covered": 2
    }
}
```

**Supplier Status Values:**
- `Normal`: Operating at full capacity
- `Force Majeure`: Supplier failure (capacity = 0)
- `Activated`: Backup supplier ramping up
- `Standby`: Backup supplier on standby (minimal volume)

### 4. Reset Function: `reset_to_baseline()`

Restores data to normal operations.

```python
from src.data_generation.generate_synthetic_data import reset_to_baseline

success = reset_to_baseline()
```

**Actions:**
1. Copies `global_sales_baseline.csv` → `global_sales_current.csv`
2. Regenerates `global_supplier_status.json` with no crisis
3. All suppliers reset to Normal/Standby status

## Usage Examples

### Example 1: Normal Operations

```python
from src.data_generation.generate_synthetic_data import generate_global_data

# Generate baseline (no crisis)
result = generate_global_data()

# All suppliers: Normal status
# No demand spikes
# Backups: Standby mode
```

**Output:**
- Europe: 760k units over 1 year (Pol-Tech only)
- North America: 1M units over 1 year (Mexico only)
- All suppliers: Normal status

### Example 2: Europe Crisis (Poland Failure + Spike)

```python
result = generate_global_data(
    spike_region="Europe",
    spike_magnitude=1.73,
    impacted_supplier="Pol-Tech (Poland)"
)

# Pol-Tech: Force Majeure (capacity = 0)
# Ankara: Activated (ramping up to 720 units/day)
# Europe demand: +73% in last 14 days
```

**Output:**
- 🔴 Pol-Tech (Poland): Force Majeure
- 🟡 Ankara Mfg (Turkey): Activated
- Europe demand spike: +73% (last 14 days)
- North America: Unaffected

### Example 3: North America Spike Only

```python
result = generate_global_data(
    spike_region="North America",
    spike_magnitude=1.5,
    impacted_supplier=None  # No supplier failure
)

# Mexico: Normal (capacity = 2500, but high demand)
# Shenzhen: Standby (not activated)
# NA demand: +50% in last 14 days
```

**Output:**
- All suppliers: Normal status
- North America demand: +50%
- Europe: Unaffected

### Example 4: Mexico Supplier Failure (No Spike)

```python
result = generate_global_data(
    spike_region=None,  # No demand spike
    spike_magnitude=1.0,
    impacted_supplier="Mexico Assembly (Monterrey)"
)

# Mexico: Force Majeure (capacity = 0)
# Shenzhen: Activated (but 38-day lead time!)
# No demand spike - but supplier can't fulfill normal demand
```

**Output:**
- 🔴 Mexico Assembly: Force Majeure
- 🟡 Shenzhen Vapes: Activated (but slow - 38 days lead time)
- Normal demand, but capacity shortage

## Data Characteristics

### Realistic Patterns

#### 1. Growth Trend
- Europe: 5% annual growth
- North America: 8% annual growth

#### 2. Seasonality
- Europe peaks: Summer (June-Aug) + December (+30%)
- NA peaks: Thanksgiving + Christmas (Nov-Dec) (+30%)
- Post-holiday dip: January-February (-15%)

#### 3. Weekly Pattern
- Monday: -10% (weekend recovery)
- Friday: +10% (weekend prep)

#### 4. Random Noise
- ±12% daily variation for realism

#### 5. Crisis Spike
- Applied to last 14 days
- Multiplier with ±5% randomness
- Only affects specified region

### Supplier Behavior

#### Primary Suppliers
- **Normal**: Full capacity production
- **Force Majeure**: Zero capacity, critical risk

#### Backup Suppliers
- **Standby**: 5% maintenance volume
- **Activated**: Ramp to 60% of primary capacity
- **Gradual Ramp**: 30-day transition period

## Integration with Dashboard

### Current Dashboard Compatibility

The existing dashboard (`src/app/dashboard.py`) uses single-region data:
- `data/sales_data.csv`
- `data/supplier_status.json`
- `data/agent_audit_log.json`

### Future Dashboard Enhancement

To visualize global data, add a new tab:

```python
# Tab 5: Global Supply Network
with tab5:
    st.header("🌍 Global Supply Network")
    
    # Load global data
    df_global = pd.read_csv('data/global_sales_current.csv')
    status_global = json.load(open('data/global_supplier_status.json'))
    
    # Region comparison charts
    fig = px.line(df_global, x='Date', y='Sales_Volume', 
                  color='Region', facet_col='Type')
    st.plotly_chart(fig)
    
    # Supplier status map
    for supplier, details in status_global['suppliers'].items():
        status_emoji = "🔴" if details['Status'] == 'Force Majeure' else "🟢"
        st.metric(f"{status_emoji} {supplier}", 
                 details['Status'], 
                 delta=f"{details['Current_Capacity']} units/day")
```

## Testing

### Quick Test

```bash
python test_global_data.py --quick
```

### Full Test Suite (Interactive)

```bash
python test_global_data.py
```

**Tests Include:**
1. Normal operations
2. Europe crisis (Poland failure + 73% spike)
3. North America spike only (50%)
4. Mexico supplier failure (no spike)
5. Data analysis and validation
6. Baseline reset

## File Locations

```
Project_Intelligent_Demand_Forecasting/
├── src/
│   └── data_generation/
│       └── generate_synthetic_data.py  # Main script (updated)
├── data/
│   ├── global_sales_current.csv        # Current scenario
│   ├── global_sales_baseline.csv       # Normal operations baseline
│   └── global_supplier_status.json     # Supplier status tracking
└── test_global_data.py                 # Test suite
```

## API Reference

### Core Functions

#### `generate_global_data(spike_region, spike_magnitude, impacted_supplier)`
Generate global multi-region supply chain data.

**Returns:** `dict` with file paths and statistics

#### `reset_to_baseline()`
Reset data to baseline (normal operations).

**Returns:** `bool` (True if successful)

### Configuration

#### `SUPPLIER_NETWORK`
Dictionary defining regions, suppliers, and characteristics.

**Structure:**
```python
{
    "Region_Name": {
        "Primary": str,
        "Backup": str,
        "Base_Volume": int,
        "Seasonality_Peak": list,
        "Growth_Rate": float
    }
}
```

## Backward Compatibility

The original `generate_supply_chain_data()` function remains unchanged:

```python
# Original single-region function still works
from src.data_generation.generate_synthetic_data import generate_supply_chain_data

generate_supply_chain_data(
    demand_multiplier=1.73,
    supplier_status="Force Majeure"
)
```

**Generates:**
- `data/sales_data.csv` (single SKU)
- `data/supplier_status.json` (single region)
- All 10 original files

## Performance

### Generation Time
- ~2-3 seconds for 1 year of data (1,464 records)
- Instant for baseline reset

### File Sizes
- `global_sales_current.csv`: ~150 KB
- `global_supplier_status.json`: ~1 KB

## Limitations

1. **Fixed Regions**: Currently 2 regions (Europe, North America)
2. **Single Product**: All suppliers produce same product
3. **Simplified Economics**: No currency conversion or tariffs
4. **Static Network**: Supplier network defined at runtime

## Future Enhancements

1. **Dynamic Regions**: Add Asia-Pacific, Latin America
2. **Multi-Product**: Different SKUs per supplier
3. **Economic Factors**: Exchange rates, tariffs, shipping costs
4. **Weather Impact**: Climate-driven disruptions
5. **Geopolitical Risk**: Trade war scenarios
6. **Real-time Updates**: Streaming data generation

---

**Version:** 2.0  
**Date:** December 12, 2025  
**Status:** ✅ Production Ready
