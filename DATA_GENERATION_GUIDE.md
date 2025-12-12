# Data Generation Refactoring - User Guide

## Overview

The `generate_synthetic_data.py` script has been refactored to support **configurable crisis scenarios** via the `generate_supply_chain_data()` function.

## Function Signature

```python
def generate_supply_chain_data(demand_multiplier=1.73, supplier_status="Force Majeure"):
    """
    Generate synthetic supply chain data with configurable crisis parameters.
    
    Args:
        demand_multiplier (float): Demand spike multiplier
            - 1.0 = normal operations
            - 1.5 = 50% spike
            - 1.73 = 73% spike (default crisis scenario)
            - >1.2 = triggers 7-day spike window (more severe)
            
        supplier_status (str): Primary supplier operational status
            - "Normal" = all suppliers operational
            - "Force Majeure" = Poland supplier in crisis
            
    Returns:
        dict: Summary statistics including spike percentage and files generated
    """
```

## Generated Files

### Standard Files (All Scenarios)
- **data/raw/sales_history.csv** - 2 years of daily sales (all SKUs)
- **data/sales_data.csv** - Simplified sales (Vuse Alto only) ✨ NEW
- **data/raw/supplier_master.csv** - 4 suppliers with configurable Poland status
- **data/raw/inventory_snapshot.csv** - Current stock levels
- **data/raw/market_news_feed.json** - Market intelligence (8 items)
- **data/risk_reports/crisis_risk_assessment.json** - Risk analysis
- **data/supplier_status.json** - Simplified supplier metadata ✨ NEW

### Supplier Reports (Unstructured Text for RAG)
- **data/supplier_reports/pol_tech_status.txt** - Poland supplier status
  - Force Majeure: Crisis notification letter
  - Normal: Routine status update
- **data/supplier_reports/anatolian_offer.txt** - Turkey alternative quote
- **data/supplier_reports/vietnam_quote.txt** - Vietnam backup option

## Usage Examples

### Example 1: Normal Operations
```python
from src.data_generation.generate_synthetic_data import generate_supply_chain_data

result = generate_supply_chain_data(
    demand_multiplier=1.0,
    supplier_status="Normal"
)

# Output:
# - No demand spike
# - All suppliers operational
# - Normal inventory levels
# - Routine status updates
```

### Example 2: Moderate Demand Spike Only
```python
result = generate_supply_chain_data(
    demand_multiplier=1.3,  # 30% increase
    supplier_status="Normal"
)

# Output:
# - 30% demand spike in last 14 days
# - All suppliers operational
# - Moderate inventory pressure
# - No crisis documentation
```

### Example 3: Severe Crisis (Default)
```python
result = generate_supply_chain_data(
    demand_multiplier=1.73,  # 73% spike
    supplier_status="Force Majeure"
)

# Output:
# - 73% demand spike in last 7 days (extreme)
# - Poland supplier in force majeure
# - Critical inventory (3.5 days remaining)
# - Full crisis documentation
```

### Example 4: Extreme Spike
```python
result = generate_supply_chain_data(
    demand_multiplier=2.5,  # 150% spike!
    supplier_status="Force Majeure"
)

# Output:
# - 150% demand spike in last 7 days
# - Poland supplier in crisis
# - Critical stockout risk
# - Emergency procurement needed
```

## Key Behavioral Changes

### Spike Window Logic
- **demand_multiplier ≤ 1.2**: Spike applied to last **14 days**
- **demand_multiplier > 1.2**: Spike applied to last **7 days** (more concentrated crisis)

### Supplier Documentation
- **supplier_status = "Normal"**: Generates routine status update letter
- **supplier_status = "Force Majeure"**: Generates force majeure declaration with:
  - Legal notice
  - Impact assessment
  - Alternative sourcing recommendations
  - Crisis portal link

### Simplified Output Files
Two new files for compatibility with simplified APIs:

1. **data/sales_data.csv**: Vuse Alto sales only with columns:
   - Date
   - Region
   - Product
   - Sales_Volume
   - Inventory_Level

2. **data/supplier_status.json**: Compact supplier metadata:
   ```json
   {
     "primary_supplier": "Pol-Tech (Poland)",
     "backup_supplier": "Ankara Mfg (Turkey)",
     "current_status": "Force Majeure",
     "risk_level": "High",
     "demand_multiplier": 1.73,
     "spike_magnitude": "+73.0%"
   }
   ```

## Testing Different Scenarios

Use the provided test script:

```bash
python test_scenarios.py
```

This will walk you through 4 different scenarios interactively.

## Integration with ML Pipeline

### Train Prophet Model
After generating data, train the forecasting model:

```bash
python src/ml/train_forecast_model.py
```

This will:
- Load `data/raw/sales_history.csv`
- Detect drift based on `demand_multiplier`
- Save model to `models/forecasting/prophet_vuse_model.pkl`

### Run AI Agents
Execute the multi-agent system:

```bash
python src/agents/supply_chain_agents.py
```

This will:
- Read supplier reports from `data/supplier_reports/`
- Analyze crisis using RAG (FAISS vector store)
- Generate procurement recommendations
- Save audit log to `data/processed/agent_audit_log.json`

### Launch Dashboard
View the complete system:

```bash
streamlit run src/app/dashboard.py --server.port 8503
```

Dashboard will display:
- Tab 1: Executive KPIs and forecast with drift alert
- Tab 2: Agent conversation and supplier reports
- Tab 3: MLOps metrics and system architecture

## Configuration Presets

For convenience, here are recommended preset configurations:

| Scenario | demand_multiplier | supplier_status | Use Case |
|----------|-------------------|-----------------|----------|
| **Normal** | 1.0 | Normal | Baseline operations testing |
| **Moderate Alert** | 1.2 | Normal | Demand management only |
| **Supply Crisis** | 1.0 | Force Majeure | Supplier risk only |
| **Perfect Storm** | 1.73 | Force Majeure | Default crisis demo |
| **Catastrophic** | 2.5 | Force Majeure | Extreme stress test |

## Return Value Structure

The function returns a dictionary with summary statistics:

```python
{
    "demand_multiplier": 1.73,
    "supplier_status": "Force Majeure",
    "spike_percentage": 73.0,
    "files_generated": 10
}
```

Use this for validation in automated workflows.

## Best Practices

1. **Start with Normal**: Always test normal scenario first
2. **Incremental Testing**: Progress from moderate → severe → extreme
3. **Retrain Models**: Re-run ML pipeline after changing scenarios
4. **Clear Cache**: Delete old forecast files before training new models
5. **Document Scenarios**: Use descriptive comments when configuring parameters

## Troubleshooting

### Issue: Spike not appearing in data
**Solution**: Check `demand_multiplier` is > 1.0 for Vuse Alto (BAT-VUSE-001)

### Issue: Force Majeure letter shows normal status
**Solution**: Verify `supplier_status="Force Majeure"` (case-sensitive)

### Issue: Files not found
**Solution**: Run data generation before ML pipeline or agents

### Issue: Spike too concentrated
**Solution**: Use `demand_multiplier < 1.2` for 14-day window instead of 7-day

## Advanced Usage

### Custom Scenario in Python Script
```python
import sys
sys.path.append('src/data_generation')
from generate_synthetic_data import generate_supply_chain_data

# Your custom scenario
result = generate_supply_chain_data(
    demand_multiplier=1.8,  # 80% spike
    supplier_status="Force Majeure"
)

print(f"Generated crisis with {result['spike_percentage']:.1f}% spike")
```

### Batch Scenario Generation
```python
scenarios = [
    (1.0, "Normal"),
    (1.3, "Normal"),
    (1.5, "Force Majeure"),
    (2.0, "Force Majeure")
]

for multiplier, status in scenarios:
    result = generate_supply_chain_data(multiplier, status)
    print(f"Scenario: {multiplier}x spike, {status} → {result['files_generated']} files")
```

## Migration Guide

### Old Code (Hardcoded Crisis)
```python
# Old way - no parameters
python src/data_generation/generate_synthetic_data.py
```

### New Code (Configurable)
```python
# New way - explicit configuration
from src.data_generation.generate_synthetic_data import generate_supply_chain_data

generate_supply_chain_data(
    demand_multiplier=1.73,
    supplier_status="Force Majeure"
)
```

Both methods work! The script still runs with defaults if called directly.

---

**Last Updated**: December 12, 2025  
**Version**: 2.0 (Refactored with configurable parameters)  
**Compatibility**: Works with existing ML pipeline and dashboard
