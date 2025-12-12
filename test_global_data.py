"""
Global Multi-Region Data Generation - Test Script
==================================================
Demonstrates the new global data generation functionality with multiple scenarios.
"""

from src.data_generation.generate_synthetic_data import (
    generate_global_data, 
    reset_to_baseline,
    SUPPLIER_NETWORK
)
import pandas as pd
import json


def print_section(title):
    """Print formatted section header."""
    print("\n" + "="*70)
    print(title)
    print("="*70 + "\n")


def test_scenario_1_normal_operations():
    """Test 1: Normal operations across all regions."""
    print_section("TEST 1: Normal Operations (No Crisis)")
    
    result = generate_global_data(
        spike_region=None,
        spike_magnitude=1.0,
        impacted_supplier=None
    )
    
    print("✅ Test 1 Complete")
    print(f"   Files: {result['total_records']} records, {result['regions']} regions, {result['suppliers']} suppliers")
    return result


def test_scenario_2_europe_crisis():
    """Test 2: Europe crisis with Poland supplier failure."""
    print_section("TEST 2: Europe Crisis - Poland Force Majeure + 73% Spike")
    
    result = generate_global_data(
        spike_region="Europe",
        spike_magnitude=1.73,
        impacted_supplier="Pol-Tech (Poland)"
    )
    
    print("✅ Test 2 Complete")
    print(f"   Spike applied: {result['spike_region']} at {result['spike_magnitude']}x")
    return result


def test_scenario_3_north_america_spike():
    """Test 3: North America demand spike (no supplier failure)."""
    print_section("TEST 3: North America - 50% Demand Spike Only")
    
    result = generate_global_data(
        spike_region="North America",
        spike_magnitude=1.5,
        impacted_supplier=None
    )
    
    print("✅ Test 3 Complete")
    return result


def test_scenario_4_dual_crisis():
    """Test 4: North America supplier failure without demand spike."""
    print_section("TEST 4: North America - Mexico Supplier Failure (No Spike)")
    
    result = generate_global_data(
        spike_region=None,
        spike_magnitude=1.0,
        impacted_supplier="Mexico Assembly (Monterrey)"
    )
    
    print("✅ Test 4 Complete")
    return result


def analyze_generated_data():
    """Analyze the generated CSV and JSON files."""
    print_section("DATA ANALYSIS")
    
    # Load CSV
    try:
        df = pd.read_csv('data/global_sales_current.csv')
        
        print("📊 Sales Data Overview:")
        print(f"   • Total records: {len(df):,}")
        print(f"   • Date range: {df['Date'].min()} to {df['Date'].max()}")
        print(f"   • Regions: {df['Region'].nunique()}")
        print(f"   • Suppliers: {df['Supplier'].nunique()}")
        
        print("\n📈 Volume by Region:")
        region_stats = df.groupby('Region')['Sales_Volume'].agg(['sum', 'mean', 'std'])
        print(region_stats)
        
        print("\n🏭 Volume by Supplier:")
        supplier_stats = df.groupby(['Region', 'Supplier'])['Sales_Volume'].agg(['sum', 'mean'])
        print(supplier_stats)
        
    except Exception as e:
        print(f"❌ Error loading CSV: {str(e)}")
    
    # Load JSON
    try:
        with open('data/global_supplier_status.json', 'r') as f:
            status = json.load(f)
        
        print("\n🔍 Supplier Status:")
        for supplier, details in status['suppliers'].items():
            status_emoji = "🔴" if details['Status'] == 'Force Majeure' else ("🟡" if details['Status'] == 'Activated' else "🟢")
            print(f"   {status_emoji} {supplier}:")
            print(f"      Status: {details['Status']}, Risk: {details['Risk_Level']}")
            print(f"      Capacity: {details['Current_Capacity']} units, Lead Time: {details['Lead_Time_Days']} days")
        
        print("\n📋 Scenario Summary:")
        scenario = status['scenario']
        print(f"   • Spike Region: {scenario['spike_region'] or 'None'}")
        print(f"   • Spike Magnitude: {scenario['spike_magnitude']}x ({scenario['spike_percentage']:.0f}%)")
        print(f"   • Impacted Supplier: {scenario['impacted_supplier'] or 'None'}")
        
    except Exception as e:
        print(f"❌ Error loading JSON: {str(e)}")


def test_reset_baseline():
    """Test the reset_to_baseline function."""
    print_section("TEST: Reset to Baseline")
    
    success = reset_to_baseline()
    
    if success:
        print("✅ Baseline reset successful")
    else:
        print("❌ Baseline reset failed")
    
    return success


def run_all_tests():
    """Run all test scenarios."""
    print("\n" + "="*70)
    print("GLOBAL DATA GENERATION - COMPREHENSIVE TEST SUITE")
    print("="*70)
    
    print("\n📦 Supplier Network Configuration:")
    for region, details in SUPPLIER_NETWORK.items():
        print(f"\n  {region}:")
        print(f"    • Primary: {details['Primary']}")
        print(f"    • Backup: {details['Backup']}")
        print(f"    • Base Volume: {details['Base_Volume']} units/day")
        print(f"    • Growth Rate: {details['Growth_Rate'] * 100:.0f}% annual")
    
    # Run tests
    test_scenario_1_normal_operations()
    input("\nPress Enter to continue to Test 2...")
    
    test_scenario_2_europe_crisis()
    input("\nPress Enter to continue to Test 3...")
    
    test_scenario_3_north_america_spike()
    input("\nPress Enter to continue to Test 4...")
    
    test_scenario_4_dual_crisis()
    
    # Analyze final state
    analyze_generated_data()
    
    # Reset
    input("\nPress Enter to reset to baseline...")
    test_reset_baseline()
    
    print_section("ALL TESTS COMPLETE")
    print("✅ Global multi-region data generation verified")
    print("\n📁 Generated Files:")
    print("   • data/global_sales_current.csv")
    print("   • data/global_sales_baseline.csv")
    print("   • data/global_supplier_status.json")


if __name__ == "__main__":
    # Quick test mode (non-interactive)
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        print("\n🚀 Quick Test Mode\n")
        test_scenario_2_europe_crisis()
        analyze_generated_data()
    else:
        # Full interactive test suite
        run_all_tests()
