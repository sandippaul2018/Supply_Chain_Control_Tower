"""
Logistics Data Generator
========================
Generates synthetic GPS tracking and risk assessment data for active shipments.

This module creates realistic logistics scenarios including:
- Multi-modal transportation (Truck, Air, Sea)
- Real-time GPS coordinates
- Risk factors (Weather, Geopolitical, None)
- ETA calculations
- Shipment status tracking

Author: Data Generation Team
Date: December 2025
Version: 1.0
"""

import json
import os
from datetime import datetime


def generate_logistics_data():
    """
    Generate synthetic logistics tracking data for active shipments.
    
    Creates a comprehensive shipment tracking dataset including:
    - European supply chain routes (Poland → UK, Turkey → UK)
    - North American routes (China → USA, Mexico → USA)
    - Real-time GPS coordinates
    - Risk assessments (Weather, Geopolitical)
    - Transport modes (Truck, Air, Sea)
    - ETA and status information
    
    Returns:
        dict: Summary statistics including total shipments, delayed count, risk distribution
    """
    
    shipments = [
        # Shipment #101: Primary European Route - DELAYED (Civil Unrest)
        {
            "id": "SHP-EU-101",
            "shipment_number": 101,
            "origin": "Pol-Tech (Poland)",
            "origin_city": "Warsaw",
            "destination": "Southampton (UK)",
            "destination_city": "Southampton",
            "mode": "Truck",
            "mode_icon": "🚛",
            "current_location": "Near German/French border",
            "lat": 50.8503,  # Approximate: Brussels/Luxembourg area
            "lon": 4.3517,
            "status": "Delayed",
            "status_color": "red",
            "risk_type": "Geopolitical",
            "risk_factor": "High",
            "risk_detail": "Civil Unrest: French farmer protests blocking major highways. Estimated 48-hour delay.",
            "delay_reason": "Border blockade due to farmer protests in France",
            "eta_days": 4,
            "eta_original": 2,
            "delay_hours": 48,
            "cargo_type": "Vuse Alto Pods (12,000 units)",
            "cargo_value_gbp": 360000,
            "priority": "Critical",
            "tracking_active": True,
            "last_update": "2025-12-12T14:30:00Z"
        },
        
        # Shipment #102: Emergency Air Freight from Turkey - ON TIME
        {
            "id": "SHP-EU-102",
            "shipment_number": 102,
            "origin": "Ankara Mfg (Turkey)",
            "origin_city": "Ankara",
            "destination": "London Heathrow (UK)",
            "destination_city": "London",
            "mode": "Air",
            "mode_icon": "✈️",
            "current_location": "Over Northern Italy",
            "lat": 47.1625,  # Approximate: Austria/Italy airspace
            "lon": 12.5600,
            "status": "On Time",
            "status_color": "green",
            "risk_type": "None",
            "risk_factor": "Low",
            "risk_detail": "Clear skies, optimal flight path. Expected arrival within 8 hours.",
            "delay_reason": None,
            "eta_days": 1,
            "eta_original": 1,
            "delay_hours": 0,
            "cargo_type": "Emergency Stock (3,500 units)",
            "cargo_value_gbp": 105000,
            "priority": "Emergency",
            "tracking_active": True,
            "last_update": "2025-12-12T14:45:00Z"
        },
        
        # Shipment #103: China to USA Sea Route - DELAYED (Storm)
        {
            "id": "SHP-NA-201",
            "shipment_number": 103,
            "origin": "Shenzhen Vapes (China)",
            "origin_city": "Shenzhen",
            "destination": "Los Angeles (USA)",
            "destination_city": "Los Angeles",
            "mode": "Sea",
            "mode_icon": "🚢",
            "current_location": "Approaching Port of Los Angeles",
            "lat": 33.75,  # Near Los Angeles Port
            "lon": -118.50,
            "status": "Delayed",
            "status_color": "orange",
            "risk_type": "Weather",
            "risk_factor": "High",
            "risk_detail": "Severe Weather: Tropical Storm 'Ciarán' forcing route diversion south. Estimated 72-hour delay.",
            "delay_reason": "Storm Ciarán - Route diversion to avoid 15-meter waves",
            "eta_days": 12,
            "eta_original": 9,
            "delay_hours": 72,
            "cargo_type": "Bulk Order (45,000 units)",
            "cargo_value_gbp": 1350000,
            "priority": "Standard",
            "tracking_active": True,
            "last_update": "2025-12-12T12:00:00Z"
        },
        
        # Shipment #104: Mexico to USA Truck - ON TIME
        {
            "id": "SHP-NA-202",
            "shipment_number": 104,
            "origin": "Mexico Assembly (Monterrey)",
            "origin_city": "Monterrey",
            "destination": "Dallas (USA)",
            "destination_city": "Dallas",
            "mode": "Truck",
            "mode_icon": "🚛",
            "current_location": "Texas Border Crossing",
            "lat": 29.5000,  # Approximate: South Texas
            "lon": -98.5000,
            "status": "On Time",
            "status_color": "green",
            "risk_type": "None",
            "risk_factor": "Low",
            "risk_detail": "Green lane clearance approved. Fast-track customs processing active.",
            "delay_reason": None,
            "eta_days": 2,
            "eta_original": 2,
            "delay_hours": 0,
            "cargo_type": "Regional Stock (8,700 units)",
            "cargo_value_gbp": 261000,
            "priority": "Standard",
            "tracking_active": True,
            "last_update": "2025-12-12T13:20:00Z"
        },
        
        # Shipment #105: Backup Route from Poland - SCHEDULED
        {
            "id": "SHP-EU-105",
            "shipment_number": 105,
            "origin": "Pol-Tech (Poland)",
            "origin_city": "Warsaw",
            "destination": "Southampton (UK)",
            "destination_city": "Southampton",
            "mode": "Truck",
            "mode_icon": "🚛",
            "current_location": "Poland Warehouse (Ready to dispatch)",
            "lat": 52.2297,  # Warsaw, Poland
            "lon": 21.0122,
            "status": "Scheduled",
            "status_color": "blue",
            "risk_type": "None",
            "risk_factor": "Low",
            "risk_detail": "Backup shipment ready to dispatch via alternative northern route (Denmark ferry) if SHP-EU-101 delays exceed 72 hours.",
            "delay_reason": None,
            "eta_days": 3,
            "eta_original": 3,
            "delay_hours": 0,
            "cargo_type": "Contingency Stock (6,000 units)",
            "cargo_value_gbp": 180000,
            "priority": "Backup",
            "tracking_active": False,
            "last_update": "2025-12-12T08:00:00Z"
        }
    ]
    
    # Calculate summary statistics
    total_shipments = len(shipments)
    delayed_count = sum(1 for s in shipments if s['status'] == 'Delayed')
    on_time_count = sum(1 for s in shipments if s['status'] == 'On Time')
    scheduled_count = sum(1 for s in shipments if s['status'] == 'Scheduled')
    
    risk_distribution = {
        'Geopolitical': sum(1 for s in shipments if s['risk_type'] == 'Geopolitical'),
        'Weather': sum(1 for s in shipments if s['risk_type'] == 'Weather'),
        'None': sum(1 for s in shipments if s['risk_type'] == 'None')
    }
    
    total_cargo_value = sum(s['cargo_value_gbp'] for s in shipments)
    at_risk_value = sum(s['cargo_value_gbp'] for s in shipments if s['status'] == 'Delayed')
    
    # Create metadata object
    metadata = {
        "generated_at": datetime.now().isoformat(),
        "total_shipments": total_shipments,
        "status_breakdown": {
            "delayed": delayed_count,
            "on_time": on_time_count,
            "scheduled": scheduled_count
        },
        "risk_distribution": risk_distribution,
        "total_cargo_value_gbp": total_cargo_value,
        "at_risk_value_gbp": at_risk_value,
        "transport_modes": {
            "truck": sum(1 for s in shipments if s['mode'] == 'Truck'),
            "air": sum(1 for s in shipments if s['mode'] == 'Air'),
            "sea": sum(1 for s in shipments if s['mode'] == 'Sea')
        },
        "description": "Active shipment tracking with real-time GPS and risk assessment"
    }
    
    # Combine shipments and metadata
    output_data = {
        "metadata": metadata,
        "shipments": shipments
    }
    
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Save to JSON file
    output_path = "data/logistics_live.json"
    with open(output_path, "w", encoding='utf-8') as f:
        json.dump(output_data, f, indent=4, ensure_ascii=False)
    
    print("=" * 70)
    print("LOGISTICS DATA GENERATION COMPLETE")
    print("=" * 70)
    print(f"📦 Total Shipments: {total_shipments}")
    print(f"✅ On Time: {on_time_count}")
    print(f"⚠️  Delayed: {delayed_count}")
    print(f"📅 Scheduled: {scheduled_count}")
    print(f"\n🚨 Risk Breakdown:")
    print(f"   - Geopolitical: {risk_distribution['Geopolitical']}")
    print(f"   - Weather: {risk_distribution['Weather']}")
    print(f"   - None: {risk_distribution['None']}")
    print(f"\n💰 Total Cargo Value: £{total_cargo_value:,.0f}")
    print(f"⚠️  At-Risk Value: £{at_risk_value:,.0f} ({(at_risk_value/total_cargo_value*100):.1f}%)")
    print(f"\n📁 Saved to: {output_path}")
    print("=" * 70)
    
    return {
        "file_path": output_path,
        "total_shipments": total_shipments,
        "delayed": delayed_count,
        "at_risk_value": at_risk_value,
        "metadata": metadata
    }


if __name__ == "__main__":
    result = generate_logistics_data()
    
    print("\n✅ Logistics tracking data ready for dashboard integration!")
    print("   Use load_logistics_data() in dashboard to visualize shipment status.")
