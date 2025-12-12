"""
Test Script: Demonstrating Different Crisis Scenarios
=====================================================
This script shows how to use the refactored generate_supply_chain_data() function
with different parameters to create various scenarios.
"""

import sys
sys.path.append('src/data_generation')
from generate_synthetic_data import generate_supply_chain_data


def test_normal_scenario():
    """Scenario 1: Normal operations (no crisis)"""
    print("\n" + "="*80)
    print("SCENARIO 1: NORMAL OPERATIONS")
    print("="*80)
    
    result = generate_supply_chain_data(
        demand_multiplier=1.0,
        supplier_status="Normal"
    )
    
    print(f"\n✅ Scenario Complete:")
    print(f"   • Demand: {result['spike_percentage']:.1f}% spike")
    print(f"   • Supplier: {result['supplier_status']}")
    print(f"   • Files generated: {result['files_generated']}")


def test_moderate_crisis():
    """Scenario 2: Moderate demand spike + Normal supplier"""
    print("\n" + "="*80)
    print("SCENARIO 2: MODERATE DEMAND SPIKE (No Supplier Issues)")
    print("="*80)
    
    result = generate_supply_chain_data(
        demand_multiplier=1.3,  # 30% spike
        supplier_status="Normal"
    )
    
    print(f"\n✅ Scenario Complete:")
    print(f"   • Demand: +{result['spike_percentage']:.1f}% spike")
    print(f"   • Supplier: {result['supplier_status']}")
    print(f"   • Files generated: {result['files_generated']}")


def test_severe_crisis():
    """Scenario 3: Massive spike + Force Majeure (default scenario)"""
    print("\n" + "="*80)
    print("SCENARIO 3: SEVERE CRISIS (Spike + Force Majeure)")
    print("="*80)
    
    result = generate_supply_chain_data(
        demand_multiplier=1.73,  # 73% spike
        supplier_status="Force Majeure"
    )
    
    print(f"\n✅ Scenario Complete:")
    print(f"   • Demand: +{result['spike_percentage']:.1f}% spike")
    print(f"   • Supplier: {result['supplier_status']}")
    print(f"   • Files generated: {result['files_generated']}")


def test_extreme_spike():
    """Scenario 4: Extreme spike (>120%) triggers 7-day window"""
    print("\n" + "="*80)
    print("SCENARIO 4: EXTREME SPIKE (>120% triggers 7-day crisis window)")
    print("="*80)
    
    result = generate_supply_chain_data(
        demand_multiplier=2.5,  # 150% spike!
        supplier_status="Force Majeure"
    )
    
    print(f"\n✅ Scenario Complete:")
    print(f"   • Demand: +{result['spike_percentage']:.1f}% spike (EXTREME)")
    print(f"   • Supplier: {result['supplier_status']}")
    print(f"   • Files generated: {result['files_generated']}")


if __name__ == "__main__":
    print("\n" + "#"*80)
    print("# SUPPLY CHAIN SCENARIO TESTING FRAMEWORK")
    print("#"*80)
    
    # Test all scenarios
    test_normal_scenario()
    
    input("\n\nPress Enter to run Scenario 2 (Moderate Crisis)...")
    test_moderate_crisis()
    
    input("\n\nPress Enter to run Scenario 3 (Severe Crisis - Default)...")
    test_severe_crisis()
    
    input("\n\nPress Enter to run Scenario 4 (Extreme Spike)...")
    test_extreme_spike()
    
    print("\n" + "="*80)
    print("ALL SCENARIOS TESTED SUCCESSFULLY! ✅")
    print("="*80)
    print("\n📊 Summary:")
    print("   • Normal operations: 0% spike, Normal supplier")
    print("   • Moderate crisis: 30% spike, Normal supplier")
    print("   • Severe crisis: 73% spike, Force Majeure")
    print("   • Extreme spike: 150% spike, Force Majeure")
    print("\n💡 The system adapts data generation based on these parameters!")
    print("   • demand_multiplier > 1.2: Uses 7-day spike window (instead of 14)")
    print("   • supplier_status = 'Force Majeure': Generates crisis documentation")
    print("\n" + "="*80 + "\n")
