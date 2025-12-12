"""
Synthetic Data Ecosystem Generator for Supply Chain Crisis Simulation
======================================================================
Project: BAT Supply Chain AI Control Tower
Scenario: Vuse Alto Menthol Pods - UK Market Crisis

Crisis Elements (Configurable):
- Demand spike (configurable via demand_multiplier parameter)
- Primary supplier status (configurable via supplier_status parameter)
- Force Majeure event requiring alternative procurement

Author: Data Engineering Team
Date: December 2025
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import os
from pathlib import Path


# Global variables to store configuration
_DEMAND_MULTIPLIER = 1.0
_SUPPLIER_STATUS = 'Normal'


def ensure_directories():
    """Create necessary directories if they don't exist."""
    directories = [
        'data/raw',
        'data/processed',
        'data/supplier_reports',
        'data/contracts',
        'data/risk_reports',
        'data/synthetic',  # Additional directory for simplified outputs
        'data'  # Root data directory
    ]
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    print("[OK] Directory structure created")


def generate_sales_history():
    """
    Generate 2 years of daily sales data with realistic patterns.
    
    Pattern Injection:
    - Base trend: Slight 5% annual growth
    - Seasonality: Higher in Summer (June-Aug) and December
    - Crisis Event: 40% spike in last 14 days for Vuse Alto Menthol
    """
    print("\n[1/6] Generating sales_history.csv...")
    
    # Date range: 2 years of daily data
    end_date = datetime.now()
    start_date = end_date - timedelta(days=730)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Product catalog
    products = [
        {'sku_id': 'BAT-VUSE-001', 'product_name': 'Vuse Alto - Menthol Pods', 'region': 'UK-Southampton', 'base_volume': 850},
        {'sku_id': 'BAT-VUSE-002', 'product_name': 'Vuse Alto - Tobacco Pods', 'region': 'UK-Southampton', 'base_volume': 620},
        {'sku_id': 'BAT-VUSE-003', 'product_name': 'Vuse Alto - Berry Pods', 'region': 'UK-Southampton', 'base_volume': 540},
        {'sku_id': 'BAT-GLOW-001', 'product_name': 'Glo Hyper+ Device', 'region': 'UK-Southampton', 'base_volume': 320},
        {'sku_id': 'BAT-GLOW-002', 'product_name': 'Glo Hyper Sticks - Rich', 'region': 'UK-Southampton', 'base_volume': 480},
    ]
    
    all_sales = []
    
    for product in products:
        for i, date in enumerate(dates):
            # Base volume
            volume = product['base_volume']
            
            # Trend: 5% annual growth
            days_elapsed = i
            trend_factor = 1 + (0.05 * days_elapsed / 365)
            volume *= trend_factor
            
            # Seasonality: Higher in summer (June-Aug) and December
            month = date.month
            if month in [6, 7, 8]:  # Summer boost
                volume *= 1.25
            elif month == 12:  # Holiday boost
                volume *= 1.35
            elif month in [1, 2]:  # Post-holiday dip
                volume *= 0.85
            
            # Weekly pattern: Lower on Mondays, higher on Fridays
            weekday = date.weekday()
            if weekday == 0:  # Monday
                volume *= 0.90
            elif weekday == 4:  # Friday
                volume *= 1.10
            
            # Random noise: ±15%
            noise = np.random.uniform(0.85, 1.15)
            volume *= noise
            
            # *** CRISIS EVENT INJECTION (Configurable) ***
            # Apply demand spike based on demand_multiplier parameter
            days_ago = (end_date - date).days
            spike_days = 7 if _DEMAND_MULTIPLIER > 1.2 else 14
            
            if product['sku_id'] == 'BAT-VUSE-001' and days_ago <= spike_days:
                # Use global demand_multiplier
                spike_factor = _DEMAND_MULTIPLIER
                # Add some randomness to make it look organic
                spike_noise = np.random.uniform(
                    max(1.0, spike_factor - 0.05),
                    spike_factor + 0.05
                )
                volume *= spike_noise
                
            volume = int(volume)
            
            all_sales.append({
                'date': date.strftime('%Y-%m-%d'),
                'sku_id': product['sku_id'],
                'product_name': product['product_name'],
                'region': product['region'],
                'sales_volume': volume
            })
    
    df_sales = pd.DataFrame(all_sales)
    df_sales.to_csv('data/raw/sales_history.csv', index=False)
    
    # Also save simplified version to data/sales_data.csv (for compatibility)
    df_sales_simple = df_sales[df_sales['sku_id'] == 'BAT-VUSE-001'].copy()
    df_sales_simple = df_sales_simple.rename(columns={
        'date': 'Date',
        'product_name': 'Product',
        'region': 'Region',
        'sales_volume': 'Sales_Volume'
    })
    df_sales_simple['Inventory_Level'] = 5000 - (df_sales_simple['Sales_Volume'].cumsum() * 0.1)
    df_sales_simple['Inventory_Level'] = df_sales_simple['Inventory_Level'].apply(lambda x: max(x, 0))
    df_sales_simple[['Date', 'Region', 'Product', 'Sales_Volume', 'Inventory_Level']].to_csv('data/sales_data.csv', index=False)
    
    print(f"   ✓ Generated {len(df_sales):,} sales records")
    print(f"   ✓ Date range: {df_sales['date'].min()} to {df_sales['date'].max()}")
    print(f"   ✓ Simplified sales_data.csv saved (Vuse Alto only)")
    
    # Show crisis spike statistics
    spike_days = 7 if _DEMAND_MULTIPLIER > 1.2 else 14
    crisis_data = df_sales[
        (df_sales['sku_id'] == 'BAT-VUSE-001') & 
        (pd.to_datetime(df_sales['date']) >= (end_date - timedelta(days=spike_days)))
    ]
    baseline_data = df_sales[
        (df_sales['sku_id'] == 'BAT-VUSE-001') & 
        (pd.to_datetime(df_sales['date']) >= (end_date - timedelta(days=30))) &
        (pd.to_datetime(df_sales['date']) < (end_date - timedelta(days=spike_days)))
    ]
    
    if len(crisis_data) > 0 and len(baseline_data) > 0:
        print(f"   ✓ Demand spike detected:")
        print(f"     - Baseline (Days {spike_days+1}-30 ago): {baseline_data['sales_volume'].mean():.0f} units/day")
        print(f"     - Spike period (Last {spike_days} days): {crisis_data['sales_volume'].mean():.0f} units/day")
        print(f"     - Spike magnitude: +{((crisis_data['sales_volume'].mean() / baseline_data['sales_volume'].mean()) - 1) * 100:.1f}%")
    
    return df_sales


def generate_supplier_master():
    """
    Generate supplier master data.
    
    Suppliers:
    - Primary: Poland (currently failing - force majeure)
    - Secondary: Turkey (higher cost, fast)
    - Backup: Vietnam (cheap, slow)
    """
    print("\n[2/6] Generating supplier_master.csv...")
    
    # Determine Poland supplier status based on configuration
    poland_status = 'FORCE_MAJEURE' if _SUPPLIER_STATUS == 'Force Majeure' else 'ACTIVE'
    
    suppliers = [
        {
            'supplier_id': 'SUP-POL-001',
            'name': 'Pol-Tech Solutions Sp. z o.o.',
            'location': 'Warsaw, Poland',
            'sku_supported': 'BAT-VUSE-001,BAT-VUSE-002,BAT-VUSE-003',  # All Vuse pods
            'base_cost': 2.45,  # USD per unit
            'lead_time_days': 7,
            'reliability_score': 0.92,  # Usually reliable (but currently failing)
            'shipping_method': 'Ground Freight',
            'contract_volume': 50000,  # Monthly capacity
            'status': poland_status  # Configurable crisis status
        },
        {
            'supplier_id': 'SUP-TUR-002',
            'name': 'Anatolian Leaf Corporation',
            'location': 'Istanbul, Turkey',
            'sku_supported': 'BAT-VUSE-001,BAT-VUSE-002,BAT-VUSE-003,BAT-GLOW-002',
            'base_cost': 2.82,  # 15% premium
            'lead_time_days': 5,
            'reliability_score': 0.88,
            'shipping_method': 'Air Freight',
            'contract_volume': 35000,
            'status': 'ACTIVE'
        },
        {
            'supplier_id': 'SUP-VNM-003',
            'name': 'Asia-Pacific Components Ltd.',
            'location': 'Ho Chi Minh City, Vietnam',
            'sku_supported': 'BAT-VUSE-001,BAT-VUSE-002,BAT-VUSE-003,BAT-GLOW-001,BAT-GLOW-002',
            'base_cost': 1.95,  # Cheapest
            'lead_time_days': 21,  # Very slow
            'reliability_score': 0.78,
            'shipping_method': 'Sea Freight',
            'contract_volume': 80000,
            'status': 'ACTIVE'
        },
        {
            'supplier_id': 'SUP-DEU-004',
            'name': 'Deutsche Tobacco Components GmbH',
            'location': 'Hamburg, Germany',
            'sku_supported': 'BAT-GLOW-001,BAT-GLOW-002',  # Only Glo products
            'base_cost': 3.10,
            'lead_time_days': 4,
            'reliability_score': 0.95,
            'shipping_method': 'Ground Freight',
            'contract_volume': 25000,
            'status': 'ACTIVE'
        }
    ]
    
    df_suppliers = pd.DataFrame(suppliers)
    df_suppliers.to_csv('data/raw/supplier_master.csv', index=False)
    
    print(f"   ✓ Generated {len(df_suppliers)} supplier records")
    print(f"   ✓ Crisis supplier: {suppliers[0]['name']} (Status: {suppliers[0]['status']})")
    
    return df_suppliers


def generate_supplier_reports():
    """
    Generate unstructured text data for RAG system.
    These simulate real business communications.
    """
    print("\n[3/6] Generating supplier reports (unstructured text)...")
    
    # 1. Poland supplier - Force Majeure notification (configurable based on supplier_status)
    crisis_date = (datetime.now() - timedelta(days=5)).strftime('%B %d, %Y')
    
    if _SUPPLIER_STATUS == "Force Majeure":
        pol_tech_report = f"""
SUBJECT: URGENT - Force Majeure Declaration & Supply Chain Disruption
FROM: Krzysztof Nowak, Supply Chain Director, Pol-Tech Solutions Sp. z o.o.
TO: British American Tobacco - Procurement Team
DATE: {crisis_date}
REF: Contract PO-2025-VUSE-UK-001

Dear BAT Procurement Team,

We regret to inform you that Pol-Tech Solutions is declaring FORCE MAJEURE under Section 12.3 of our Master Supply Agreement, effective immediately.

SITUATION OVERVIEW:
Our primary raw material supplier (nicotine salt crystals from Sigma-Aldrich Poznań) has experienced a catastrophic production line failure due to a chemical reactor malfunction. The facility has been shut down by Polish regulatory authorities (PPIS) pending safety investigation.

IMPACT ON BAT OPERATIONS:
- SKU Affected: BAT-VUSE-001 (Vuse Alto - Menthol Pods)
- Expected Outage Duration: 21-25 days (minimum)
- Current Inventory: Sufficient for 3 days of normal production only
- Contractual Volume at Risk: 50,000 units/month

ALTERNATIVE SOURCING ATTEMPTS:
We have explored emergency procurement from:
1. Hungarian supplier (Teva Pharmaceuticals) - DECLINED due to capacity constraints
2. German alternatives - Lead time 45+ days (unacceptable)
3. Spot market purchases - Prohibitively expensive (340% premium)

RECOMMENDED ACTIONS:
1. Activate secondary supplier agreements (Turkey, Vietnam)
2. Consider air freight expedite (we can assist with logistics coordination)
3. Temporary product substitution (Tobacco variant instead of Menthol)

We are working 24/7 to restore supply chain continuity. Daily updates will be provided via our crisis portal: https://crisis.poltech.pl/bat-2025

Apologies for this unprecedented disruption.

Best regards,
Krzysztof Nowak
Supply Chain Director
Pol-Tech Solutions Sp. z o.o.
Warsaw, Poland
Tel: +48 22 123 4567
Email: k.nowak@poltech.pl

LEGAL NOTICE: This communication constitutes formal Force Majeure notification under Polish Contract Law (Kodeks Cywilny, Art. 471).
"""
    else:
        pol_tech_report = f"""
SUBJECT: Monthly Supply Status Update
FROM: Krzysztof Nowak, Supply Chain Director, Pol-Tech Solutions Sp. z o.o.
TO: British American Tobacco - Procurement Team
DATE: {crisis_date}
REF: Contract PO-2025-VUSE-UK-001

Dear BAT Procurement Team,

This is our routine monthly status update confirming normal operations.

SITUATION OVERVIEW:
All production lines operating normally. Raw material inventory at 45-day coverage. No disruptions anticipated.

CURRENT STATUS:
- SKU: BAT-VUSE-001 (Vuse Alto - Menthol Pods)
- Production Capacity: 100% operational
- Lead Time: 7 days (standard)
- Contractual Volume: 50,000 units/month (on track)

Quality metrics remain excellent with 99.2% first-pass yield.

Best regards,
Krzysztof Nowak
Supply Chain Director
Pol-Tech Solutions Sp. z o.o.
Warsaw, Poland
Tel: +48 22 123 4567
Email: k.nowak@poltech.pl
"""
    
    with open('data/supplier_reports/pol_tech_status.txt', 'w', encoding='utf-8') as f:
        f.write(pol_tech_report)
    
    # 2. Turkey supplier - Alternative offer
    anatolian_offer = """
Subject: RE: URGENT - Emergency Supply Request for Vuse Alto Pods
From: Mehmet Yılmaz <m.yilmaz@anatolianleaf.com.tr>
To: procurement@bat.com
Date: {offer_date}
Priority: HIGH

Dear BAT Procurement,

Thank you for reaching out regarding emergency supply coverage for BAT-VUSE-001 (Menthol Pods).

GOOD NEWS: We can help!

EXPEDITED SUPPLY OFFER:
✓ Available Volume: 35,000 units (our full monthly capacity)
✓ Delivery Timeline: 5-7 days (via Turkish Airlines Cargo to London Heathrow)
✓ Quality Certification: ISO 9001, TPD compliance verified
✓ Previous BAT Experience: We supplied your Berlin facility in 2023 with zero quality issues

PRICING STRUCTURE:
- Base Unit Cost: $2.82/unit (vs. Poland $2.45)
- Air Freight Surcharge: $0.38/unit
- Total Delivered Cost: $3.20/unit
- Premium vs. Poland: +15% (+$0.37/unit)

BUSINESS JUSTIFICATION:
While our pricing is higher, consider:
1. SPEED: 5 days vs. 21+ days (Vietnam alternative)
2. RELIABILITY: 88% on-time delivery rate (audited by SGS)
3. ZERO STOCKOUT RISK: We maintain 2-week safety stock for BAT SKUs
4. FLEXIBLE PAYMENT TERMS: Net-45 available for established partners

NEXT STEPS:
Reply with PO confirmation by EOD Thursday, and we can have the first shipment (17,500 units) airborne by Saturday morning. Remaining volume ships the following week.

Our team is standing by 24/7 to support this critical situation.

Best regards,
Mehmet Yılmaz
Regional Sales Director - Western Europe
Anatolian Leaf Corporation
Istanbul, Turkey
Mobile: +90 532 123 4567
Email: m.yilmaz@anatolianleaf.com.tr

P.S. - We've cc'd our logistics partner (DHL Supply Chain) to expedite customs clearance through Southampton Port.
"""
    
    with open('data/supplier_reports/anatolian_offer.txt', 'w', encoding='utf-8') as f:
        f.write(anatolian_offer.format(
            offer_date=(datetime.now() - timedelta(days=3)).strftime('%B %d, %Y')
        ))
    
    # 3. Vietnam supplier - Standard quote (too slow)
    vietnam_quote = """
QUOTATION DOCUMENT
==================
Asia-Pacific Components Ltd.
Ho Chi Minh City, Vietnam

TO: British American Tobacco UK
ATTN: Emergency Procurement Office
DATE: {quote_date}
QUOTE REF: APAC-Q-2025-1847

Product: Vuse Alto Menthol Pod Components (BAT-VUSE-001)
Quantity: 50,000 units
Delivery Destination: Southampton Distribution Center, UK

PRICING:
- Unit Price (FOB HCMC): $1.95 USD
- Sea Freight (20ft Container): $4,200 USD
- Insurance & Handling: $850 USD
- Total Cost: $102,550 USD ($2.05/unit delivered)

LEAD TIME:
- Production: 7-10 days
- Sea Freight Transit: 28-32 days
- Customs Clearance: 3-5 days
- TOTAL TIMELINE: 38-47 days

PAYMENT TERMS: 50% deposit, 50% on Bill of Lading

QUALITY ASSURANCE:
- ISO 9001:2015 Certified
- GMP Compliant Facility
- Third-party testing available (SGS Vietnam)

NOTE: This timeline does not meet your stated "emergency" requirements. We recommend air freight upgrade (+$1.20/unit) to reduce transit to 5-7 days if urgency is critical.

Valid until: {expiry_date}

Prepared by:
Nguyen Thi Mai
Export Sales Manager
Asia-Pacific Components Ltd.
"""
    
    with open('data/supplier_reports/vietnam_quote.txt', 'w', encoding='utf-8') as f:
        f.write(vietnam_quote.format(
            quote_date=(datetime.now() - timedelta(days=2)).strftime('%d %B %Y'),
            expiry_date=(datetime.now() + timedelta(days=14)).strftime('%d %B %Y')
        ))
    
    print("   ✓ pol_tech_status.txt (Force Majeure notification)")
    print("   ✓ anatolian_offer.txt (Turkey alternative - expedited)")
    print("   ✓ vietnam_quote.txt (Backup option - too slow)")


def generate_market_news_feed():
    """
    Generate news feed JSON simulating market intelligence.
    Mix of signal (relevant) and noise (general news).
    """
    print("\n[4/6] Generating market_news_feed.json...")
    
    news_items = [
        # SIGNAL: Competitor issue explaining demand spike
        {
            'date': (datetime.now() - timedelta(days=16)).strftime('%Y-%m-%d'),
            'source': 'Reuters UK',
            'headline': 'Juul-X Initiates Voluntary Recall of Menthol Pods Across UK Market',
            'summary': 'Competitor Juul-X has recalled 2.3 million menthol pod units following battery safety concerns. UK retailers report immediate stockouts. Industry analysts expect Vuse and Glo to capture displaced demand.',
            'relevance': 'HIGH',
            'impact': 'POSITIVE'
        },
        {
            'date': (datetime.now() - timedelta(days=14)).strftime('%Y-%m-%d'),
            'source': 'Financial Times',
            'headline': 'BAT Vaping Products See Surge in UK Market Share Following Juul Recall',
            'summary': 'British American Tobacco reports 40% spike in Vuse Alto sales as consumers switch from recalled Juul products. Southampton distribution hub working overtime to meet demand.',
            'relevance': 'HIGH',
            'impact': 'POSITIVE'
        },
        # SIGNAL: Supply chain disruption
        {
            'date': (datetime.now() - timedelta(days=6)).strftime('%Y-%m-%d'),
            'source': 'Supply Chain Digest',
            'headline': 'Polish Chemical Plant Shutdown Disrupts European Nicotine Supply',
            'summary': 'Sigma-Aldrich facility in Poznań shut down by regulators after reactor malfunction. Plant supplies 30% of European pharmaceutical-grade nicotine. Lead suppliers expect 3-week outage minimum.',
            'relevance': 'HIGH',
            'impact': 'NEGATIVE'
        },
        # SIGNAL: Alternative sourcing insight
        {
            'date': (datetime.now() - timedelta(days=4)).strftime('%Y-%m-%d'),
            'source': 'Global Trade Magazine',
            'headline': 'Turkish Tobacco Suppliers Ramp Up Air Freight to EU Amid Poland Outage',
            'summary': 'Anatolian Leaf Corp and other Turkish manufacturers capitalize on Polish supply disruption, offering expedited shipping to European clients at premium rates.',
            'relevance': 'MEDIUM',
            'impact': 'NEUTRAL'
        },
        # NOISE: General market news
        {
            'date': (datetime.now() - timedelta(days=10)).strftime('%Y-%m-%d'),
            'source': 'Bloomberg',
            'headline': 'UK Vaping Market Projected to Grow 12% in 2025',
            'summary': 'Market research firm predicts continued growth in reduced-risk products as traditional cigarette sales decline.',
            'relevance': 'LOW',
            'impact': 'NEUTRAL'
        },
        {
            'date': (datetime.now() - timedelta(days=8)).strftime('%Y-%m-%d'),
            'source': 'The Guardian',
            'headline': 'UK Government Proposes Stricter Vaping Regulations for Youth Protection',
            'summary': 'New legislation would ban disposable vapes and restrict flavored pod advertising near schools.',
            'relevance': 'MEDIUM',
            'impact': 'NEGATIVE'
        },
        {
            'date': (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d'),
            'source': 'Tobacco Reporter',
            'headline': 'BAT Announces Q4 2024 Results: Strong Performance in Next-Gen Products',
            'summary': 'British American Tobacco reports 18% revenue growth in heated tobacco and vaping categories.',
            'relevance': 'LOW',
            'impact': 'POSITIVE'
        },
        {
            'date': (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d'),
            'source': 'Industry Today',
            'headline': 'Vietnam Manufacturing Sector Expands Capacity for Vaping Components',
            'summary': 'Southeast Asian suppliers invest in automation to compete with European manufacturers on cost and quality.',
            'relevance': 'LOW',
            'impact': 'NEUTRAL'
        }
    ]
    
    with open('data/raw/market_news_feed.json', 'w', encoding='utf-8') as f:
        json.dump(news_items, f, indent=2, ensure_ascii=False)
    
    print(f"   ✓ Generated {len(news_items)} news articles")
    print(f"   ✓ Signal items (HIGH relevance): {sum(1 for item in news_items if item['relevance'] == 'HIGH')}")
    print(f"   ✓ Noise items (LOW relevance): {sum(1 for item in news_items if item['relevance'] == 'LOW')}")


def generate_inventory_snapshot():
    """
    Generate current inventory levels showing low stock for crisis SKU.
    """
    print("\n[5/6] Generating inventory_snapshot.csv...")
    
    inventory = [
        {
            'sku_id': 'BAT-VUSE-001',
            'product_name': 'Vuse Alto - Menthol Pods',
            'warehouse': 'Southampton-Main',
            'current_stock': 4200,  # Only 3.5 days of supply at current demand
            'reorder_point': 8500,
            'safety_stock': 6000,
            'status': 'CRITICAL',  # Below safety stock
            'days_of_supply': 3.5,
            'last_restock_date': (datetime.now() - timedelta(days=18)).strftime('%Y-%m-%d')
        },
        {
            'sku_id': 'BAT-VUSE-002',
            'product_name': 'Vuse Alto - Tobacco Pods',
            'warehouse': 'Southampton-Main',
            'current_stock': 12400,
            'reorder_point': 7000,
            'safety_stock': 5000,
            'status': 'NORMAL',
            'days_of_supply': 18,
            'last_restock_date': (datetime.now() - timedelta(days=12)).strftime('%Y-%m-%d')
        },
        {
            'sku_id': 'BAT-VUSE-003',
            'product_name': 'Vuse Alto - Berry Pods',
            'warehouse': 'Southampton-Main',
            'current_stock': 9800,
            'reorder_point': 6500,
            'safety_stock': 4500,
            'status': 'NORMAL',
            'days_of_supply': 16,
            'last_restock_date': (datetime.now() - timedelta(days=10)).strftime('%Y-%m-%d')
        },
        {
            'sku_id': 'BAT-GLOW-001',
            'product_name': 'Glo Hyper+ Device',
            'warehouse': 'Southampton-Main',
            'current_stock': 6700,
            'reorder_point': 4000,
            'safety_stock': 3000,
            'status': 'NORMAL',
            'days_of_supply': 21,
            'last_restock_date': (datetime.now() - timedelta(days=15)).strftime('%Y-%m-%d')
        },
        {
            'sku_id': 'BAT-GLOW-002',
            'product_name': 'Glo Hyper Sticks - Rich',
            'warehouse': 'Southampton-Main',
            'current_stock': 8900,
            'reorder_point': 5500,
            'safety_stock': 4000,
            'status': 'NORMAL',
            'days_of_supply': 17,
            'last_restock_date': (datetime.now() - timedelta(days=9)).strftime('%Y-%m-%d')
        }
    ]
    
    df_inventory = pd.DataFrame(inventory)
    df_inventory.to_csv('data/raw/inventory_snapshot.csv', index=False)
    
    print(f"   ✓ Generated inventory records for {len(inventory)} SKUs")
    print(f"   ✓ CRITICAL ALERT: {inventory[0]['sku_id']} only has {inventory[0]['days_of_supply']} days of supply!")


def generate_risk_assessment():
    """
    Generate risk assessment data for the crisis scenario.
    """
    print("\n[6/6] Generating risk_assessment.json...")
    
    risk_data = {
        'assessment_date': datetime.now().strftime('%Y-%m-%d'),
        'crisis_severity': 'HIGH',
        'affected_products': ['BAT-VUSE-001'],
        'risks': [
            {
                'risk_id': 'RISK-001',
                'category': 'Supply Chain',
                'description': 'Primary supplier (Poland) force majeure - raw material shortage',
                'probability': 1.0,  # Already happened
                'impact': 'HIGH',
                'financial_exposure': 2400000,  # USD
                'mitigation_status': 'IN_PROGRESS',
                'recommended_actions': [
                    'Activate Turkey supplier (Anatolian Leaf) with air freight',
                    'Negotiate emergency pricing with alternative suppliers',
                    'Consider temporary product substitution (Tobacco for Menthol)'
                ]
            },
            {
                'risk_id': 'RISK-002',
                'category': 'Demand',
                'description': 'Unexpected 40% demand surge due to Juul-X competitor recall',
                'probability': 1.0,
                'impact': 'HIGH',
                'financial_exposure': 1800000,  # Lost sales if stockout occurs
                'mitigation_status': 'MONITORING',
                'recommended_actions': [
                    'Increase production forecast by 35% for next 60 days',
                    'Pre-position safety stock in regional warehouses',
                    'Coordinate with marketing on competitor messaging'
                ]
            },
            {
                'risk_id': 'RISK-003',
                'category': 'Inventory',
                'description': 'Critical stock level - only 3.5 days supply remaining',
                'probability': 1.0,
                'impact': 'CRITICAL',
                'financial_exposure': 5200000,  # Stockout cost (lost sales + market share)
                'mitigation_status': 'URGENT',
                'recommended_actions': [
                    'Expedite orders from all available suppliers',
                    'Implement customer allocation strategy',
                    'Notify key retail partners of potential shortages'
                ]
            },
            {
                'risk_id': 'RISK-004',
                'category': 'Financial',
                'description': 'Premium pricing from alternative suppliers (15% cost increase)',
                'probability': 0.85,
                'impact': 'MEDIUM',
                'financial_exposure': 425000,  # Additional cost for 3-week period
                'mitigation_status': 'ACCEPTED',
                'recommended_actions': [
                    'Negotiate volume discounts with Turkey supplier',
                    'Evaluate pass-through pricing to customers',
                    'Review insurance claim options under supply chain policy'
                ]
            }
        ],
        'overall_risk_score': 8.7,  # Out of 10
        'executive_summary': 'URGENT ACTION REQUIRED: Perfect storm of supply disruption and demand spike requires immediate alternative sourcing. Recommend approving Turkey supplier premium to avoid stockout.'
    }
    
    with open('data/risk_reports/crisis_risk_assessment.json', 'w', encoding='utf-8') as f:
        json.dump(risk_data, f, indent=2, ensure_ascii=False)
    
    print(f"   ✓ Generated risk assessment with {len(risk_data['risks'])} identified risks")
    print(f"   ✓ Overall risk score: {risk_data['overall_risk_score']}/10 (CRITICAL)")


def generate_supplier_status_json():
    """
    Generate simplified supplier status JSON file (for compatibility with simplified API).
    """
    print("\n[7/7] Generating supplier_status.json (simplified format)...")
    
    supplier_info = {
        "primary_supplier": "Pol-Tech (Poland)",
        "backup_supplier": "Ankara Mfg (Turkey)",
        "contract_terms": "Standard Incoterms 2020",
        "current_status": _SUPPLIER_STATUS,
        "risk_level": "High" if _SUPPLIER_STATUS == "Force Majeure" else "Low",
        "last_audit": (datetime.now() - timedelta(days=15)).strftime("%Y-%m-%d"),
        "demand_multiplier": _DEMAND_MULTIPLIER,
        "spike_magnitude": f"+{(_DEMAND_MULTIPLIER - 1.0) * 100:.1f}%" if _DEMAND_MULTIPLIER > 1.0 else "Normal"
    }
    
    with open("data/supplier_status.json", "w") as f:
        json.dump(supplier_info, f, indent=4)
    
    print(f"   ✓ Supplier status saved (Status: {_SUPPLIER_STATUS})")


def print_summary():
    """Print generation summary."""
    print("\n" + "="*70)
    print("SYNTHETIC DATA GENERATION COMPLETE")
    print("="*70)
    print("\n📁 Files Created:")
    print("   [CSV] data/raw/sales_history.csv - 2 years daily sales")
    print("   [CSV] data/sales_data.csv - Simplified sales (Vuse Alto only)")
    print("   [CSV] data/raw/supplier_master.csv - 4 suppliers")
    print("   [CSV] data/raw/inventory_snapshot.csv - Current stock levels")
    print("   [TXT] data/supplier_reports/pol_tech_status.txt - Supplier status letter")
    print("   [TXT] data/supplier_reports/anatolian_offer.txt - Turkey alternative")
    print("   [TXT] data/supplier_reports/vietnam_quote.txt - Backup option")
    print("   [JSON] data/raw/market_news_feed.json - 8 news items")
    print("   [JSON] data/risk_reports/crisis_risk_assessment.json - Risk analysis")
    print("   [JSON] data/supplier_status.json - Simplified supplier status")
    
    print("\n🎯 Scenario Configuration:")
    print(f"   Demand Multiplier: {_DEMAND_MULTIPLIER}x ({'+' if _DEMAND_MULTIPLIER > 1.0 else ''}{(_DEMAND_MULTIPLIER - 1.0) * 100:.1f}%)")
    print(f"   Supplier Status: {_SUPPLIER_STATUS}")
    print(f"   Product: Vuse Alto - Menthol Pods (BAT-VUSE-001)")
    print(f"   Market: UK - Southampton Hub")
    
    if _DEMAND_MULTIPLIER > 1.2:
        spike_days = 7
        print(f"   ⚠️  MASSIVE SPIKE: Last {spike_days} days show extreme demand")
    elif _DEMAND_MULTIPLIER > 1.0:
        spike_days = 14
        print(f"   ⚠️  Demand spike: Last {spike_days} days elevated")
    else:
        print(f"   ✓ Normal demand pattern")
    
    if _SUPPLIER_STATUS == "Force Majeure":
        print(f"   🚨 CRISIS: Poland supplier force majeure declared")
    else:
        print(f"   ✓ Normal supplier operations")
    
    print("\n💡 Next Steps:")
    print("   1. Train Prophet model: python src/ml/train_forecast_model.py")
    print("   2. Run AI agents: python src/agents/supply_chain_agents.py")
    print("   3. Launch dashboard: streamlit run src/app/dashboard.py --server.port 8503")
    
    print("\n" + "="*70)
    print("Ready for AI Control Tower demo! 🚀")
    print("="*70 + "\n")


def generate_supply_chain_data(demand_multiplier=1.73, supplier_status="Force Majeure"):
    """
    Main data generation function with configurable crisis parameters.
    
    Args:
        demand_multiplier (float): Demand spike multiplier. 
                                   1.0 = normal, 1.5 = 50% spike, 1.73 = 73% spike (default crisis)
                                   >1.2 triggers massive spike in last 7 days (instead of 14)
        supplier_status (str): Supplier operational status.
                              "Normal" = all suppliers operational
                              "Force Majeure" = Poland supplier in crisis (default)
    
    Returns:
        dict: Summary statistics of generated data
    
    Example:
        # Generate normal scenario
        generate_supply_chain_data(demand_multiplier=1.0, supplier_status="Normal")
        
        # Generate moderate crisis
        generate_supply_chain_data(demand_multiplier=1.3, supplier_status="Force Majeure")
        
        # Generate severe crisis (default)
        generate_supply_chain_data(demand_multiplier=1.73, supplier_status="Force Majeure")
    """
    global _DEMAND_MULTIPLIER, _SUPPLIER_STATUS
    _DEMAND_MULTIPLIER = demand_multiplier
    _SUPPLIER_STATUS = supplier_status
    
    print("\n")
    print("="*70)
    print("BAT SUPPLY CHAIN - SYNTHETIC DATA GENERATOR")
    print("="*70)
    print(f"Configuration:")
    print(f"  • Demand Multiplier: {demand_multiplier}x")
    print(f"  • Supplier Status: {supplier_status}")
    print("="*70)
    
    # Create directory structure
    ensure_directories()
    
    # Generate all data files
    generate_sales_history()
    generate_supplier_master()
    generate_supplier_reports()
    generate_market_news_feed()
    generate_inventory_snapshot()
    generate_risk_assessment()
    generate_supplier_status_json()
    
    # Print summary
    print_summary()
    
    return {
        "demand_multiplier": demand_multiplier,
        "supplier_status": supplier_status,
        "spike_percentage": (demand_multiplier - 1.0) * 100,
        "files_generated": 10
    }


def main():
    """
    Main execution function.
    Runs with default crisis scenario parameters (73% spike + Force Majeure).
    """
    generate_supply_chain_data(demand_multiplier=1.73, supplier_status="Force Majeure")


# ============================================================================
# GLOBAL MULTI-REGION DATA GENERATION
# ============================================================================
# New functionality for multi-region, multi-supplier supply chain simulation
# ============================================================================


# Supplier Network Configuration
SUPPLIER_NETWORK = {
    "Europe": {
        "Primary": "Pol-Tech (Poland)",
        "Backup": "Ankara Mfg (Turkey)",
        "Base_Volume": 1200,
        "Seasonality_Peak": [6, 7, 8, 12],  # Summer + December
        "Growth_Rate": 0.05  # 5% annual growth
    },
    "North America": {
        "Primary": "Mexico Assembly (Monterrey)",
        "Backup": "Shenzhen Vapes (China)",
        "Base_Volume": 2500,
        "Seasonality_Peak": [11, 12],  # Thanksgiving + Christmas
        "Growth_Rate": 0.08  # 8% annual growth
    }
}


def generate_global_data(spike_region=None, spike_magnitude=1.0, impacted_supplier=None):
    """
    Generate global multi-region supply chain data with configurable crisis scenarios.
    
    This function creates a comprehensive dataset covering multiple regions and suppliers,
    allowing simulation of regional disruptions and demand spikes.
    
    Args:
        spike_region (str): Region to apply demand spike ("Europe" or "North America"). 
                           None = no spike.
        spike_magnitude (float): Demand multiplier for spike (1.0 = normal, 2.0 = double).
        impacted_supplier (str): Specific supplier to mark as "Force Majeure".
                                Examples: "Pol-Tech (Poland)", "Mexico Assembly (Monterrey)"
    
    Returns:
        dict: Summary of generated data including file paths and statistics
    
    Example:
        # Normal operations (no crisis)
        generate_global_data()
        
        # Europe crisis: 73% spike + Poland supplier failure
        generate_global_data(
            spike_region="Europe",
            spike_magnitude=1.73,
            impacted_supplier="Pol-Tech (Poland)"
        )
        
        # North America crisis: 50% spike, no supplier failure
        generate_global_data(
            spike_region="North America",
            spike_magnitude=1.5,
            impacted_supplier=None
        )
    """
    print("\n")
    print("="*70)
    print("GLOBAL MULTI-REGION DATA GENERATOR")
    print("="*70)
    print(f"Configuration:")
    print(f"  • Spike Region: {spike_region or 'None (Normal Operations)'}")
    print(f"  • Spike Magnitude: {spike_magnitude}x ({(spike_magnitude - 1.0) * 100:.0f}% increase)")
    print(f"  • Impacted Supplier: {impacted_supplier or 'None'}")
    print("="*70)
    
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    all_data = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)  # 1 year of data
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Track status for all suppliers
    supplier_status_map = {}
    
    print(f"\n[1/3] Generating sales data for {len(dates)} days across {len(SUPPLIER_NETWORK)} regions...")
    
    for region, details in SUPPLIER_NETWORK.items():
        print(f"\n  Processing {region}:")
        
        # ----------------------------------------------------------------
        # PRIMARY SUPPLIER
        # ----------------------------------------------------------------
        primary = details['Primary']
        base_vol = details['Base_Volume']
        seasonality_peak = details['Seasonality_Peak']
        growth_rate = details['Growth_Rate']
        
        print(f"    • {primary} (Primary)")
        
        # Generate base pattern
        sales = []
        for i, date in enumerate(dates):
            vol = base_vol
            
            # Trend: Annual growth
            days_elapsed = i
            trend_factor = 1 + (growth_rate * days_elapsed / 365)
            vol *= trend_factor
            
            # Seasonality: Higher in peak months
            month = date.month
            if month in seasonality_peak:
                vol *= 1.30
            elif month in [1, 2]:  # Post-holiday dip
                vol *= 0.85
            
            # Weekly pattern
            weekday = date.weekday()
            if weekday == 0:  # Monday
                vol *= 0.90
            elif weekday == 4:  # Friday
                vol *= 1.10
            
            # Random noise: ±12%
            noise = np.random.uniform(0.88, 1.12)
            vol *= noise
            
            # Apply demand spike if this is the target region
            days_ago = (end_date - date).days
            if spike_region == region and spike_magnitude > 1.0 and days_ago <= 14:
                # Apply spike with some randomness
                spike_noise = np.random.uniform(
                    max(1.0, spike_magnitude - 0.05),
                    spike_magnitude + 0.05
                )
                vol *= spike_noise
            
            sales.append(int(vol))
        
        # Create DataFrame for primary supplier
        df_primary = pd.DataFrame({
            'Date': dates,
            'Region': region,
            'Supplier': primary,
            'Type': 'Primary',
            'Sales_Volume': sales,
            'Inventory_Level': 0  # Will calculate below
        })
        
        # Calculate rolling inventory
        cumulative_sales = df_primary['Sales_Volume'].cumsum()
        max_inventory = base_vol * 5
        df_primary['Inventory_Level'] = (max_inventory - (cumulative_sales * 0.03)) % max_inventory
        df_primary['Inventory_Level'] = df_primary['Inventory_Level'].apply(lambda x: int(abs(x)))
        
        all_data.append(df_primary)
        
        # Set supplier status
        status = "Force Majeure" if impacted_supplier == primary else "Normal"
        risk_level = "Critical" if status == "Force Majeure" else "Low"
        
        supplier_status_map[primary] = {
            "Region": region,
            "Type": "Primary",
            "Status": status,
            "Risk_Level": risk_level,
            "Base_Volume": base_vol,
            "Current_Capacity": 0 if status == "Force Majeure" else base_vol,
            "Lead_Time_Days": 7 if region == "Europe" else 5,
            "Cost_Per_Unit_USD": 2.45 if region == "Europe" else 3.20
        }
        
        # ----------------------------------------------------------------
        # BACKUP SUPPLIER
        # ----------------------------------------------------------------
        backup = details['Backup']
        print(f"    • {backup} (Backup)")
        
        # Backup suppliers usually have low maintenance volume
        # But increase if primary is impacted
        if impacted_supplier == primary:
            # Backup activated - ramp up volume
            backup_vol = base_vol * 0.60  # 60% of primary capacity
            backup_noise_range = (0.90, 1.10)
        else:
            # Backup on standby - minimal volume
            backup_vol = base_vol * 0.05  # 5% maintenance volume
            backup_noise_range = (0.80, 1.20)
        
        backup_sales = []
        for i in range(len(dates)):
            vol = backup_vol
            noise = np.random.uniform(*backup_noise_range)
            vol *= noise
            
            # If backup is activated, show gradual ramp-up in last 30 days
            if impacted_supplier == primary:
                days_ago = len(dates) - i
                if days_ago <= 30:
                    ramp_factor = 1 - (days_ago / 30) * 0.5  # Ramp from 50% to 100%
                    vol *= ramp_factor
            
            backup_sales.append(int(max(vol, 0)))
        
        df_backup = pd.DataFrame({
            'Date': dates,
            'Region': region,
            'Supplier': backup,
            'Type': 'Backup',
            'Sales_Volume': backup_sales,
            'Inventory_Level': int(base_vol * 2)  # Fixed backup inventory
        })
        
        all_data.append(df_backup)
        
        backup_status = "Activated" if impacted_supplier == primary else "Standby"
        
        supplier_status_map[backup] = {
            "Region": region,
            "Type": "Backup",
            "Status": backup_status,
            "Risk_Level": "Low",
            "Base_Volume": int(backup_vol),
            "Current_Capacity": int(base_vol * 0.60) if backup_status == "Activated" else int(base_vol * 0.05),
            "Lead_Time_Days": 5 if "Turkey" in backup else 38,
            "Cost_Per_Unit_USD": 2.82 if "Turkey" in backup else 2.10
        }
    
    # ----------------------------------------------------------------
    # COMPILE AND SAVE DATA
    # ----------------------------------------------------------------
    print(f"\n[2/3] Compiling global dataset...")
    
    final_df = pd.concat(all_data, ignore_index=True)
    
    # Save current state
    current_path = "data/global_sales_current.csv"
    final_df.to_csv(current_path, index=False)
    print(f"  ✓ Saved: {current_path} ({len(final_df):,} records)")
    
    # Save baseline (only if it doesn't exist)
    baseline_path = "data/global_sales_baseline.csv"
    if not os.path.exists(baseline_path):
        final_df.to_csv(baseline_path, index=False)
        print(f"  ✓ Created baseline: {baseline_path}")
    else:
        print(f"  ℹ Baseline exists: {baseline_path} (not overwritten)")
    
    # ----------------------------------------------------------------
    # SAVE SUPPLIER STATUS JSON
    # ----------------------------------------------------------------
    print(f"\n[3/3] Saving supplier status...")
    
    status_path = "data/global_supplier_status.json"
    
    status_output = {
        "generated_timestamp": datetime.now().isoformat(),
        "scenario": {
            "spike_region": spike_region,
            "spike_magnitude": spike_magnitude,
            "spike_percentage": (spike_magnitude - 1.0) * 100,
            "impacted_supplier": impacted_supplier
        },
        "suppliers": supplier_status_map,
        "summary": {
            "total_suppliers": len(supplier_status_map),
            "critical_suppliers": sum(1 for s in supplier_status_map.values() if s['Risk_Level'] == 'Critical'),
            "activated_backups": sum(1 for s in supplier_status_map.values() if s['Status'] == 'Activated'),
            "regions_covered": len(SUPPLIER_NETWORK)
        }
    }
    
    with open(status_path, "w") as f:
        json.dump(status_output, f, indent=4)
    
    print(f"  ✓ Saved: {status_path}")
    
    # ----------------------------------------------------------------
    # PRINT STATISTICS
    # ----------------------------------------------------------------
    print("\n" + "="*70)
    print("GENERATION COMPLETE")
    print("="*70)
    
    print("\n📊 Statistics by Region:")
    for region in SUPPLIER_NETWORK.keys():
        region_data = final_df[final_df['Region'] == region]
        total_vol = region_data['Sales_Volume'].sum()
        avg_daily = region_data['Sales_Volume'].mean()
        
        print(f"\n  {region}:")
        print(f"    • Total volume: {total_vol:,} units (1 year)")
        print(f"    • Average daily: {avg_daily:.0f} units/day")
        print(f"    • Suppliers: {region_data['Supplier'].nunique()}")
    
    print("\n🏭 Supplier Status Summary:")
    for supplier, status in supplier_status_map.items():
        status_emoji = "🔴" if status['Status'] == 'Force Majeure' else ("🟡" if status['Status'] == 'Activated' else "🟢")
        print(f"  {status_emoji} {supplier}: {status['Status']} ({status['Risk_Level']} risk)")
    
    if spike_region:
        print(f"\n⚠️  Crisis Scenario Active:")
        print(f"    • Region: {spike_region}")
        print(f"    • Demand spike: +{(spike_magnitude - 1.0) * 100:.0f}%")
        if impacted_supplier:
            print(f"    • Impacted: {impacted_supplier}")
    else:
        print(f"\n✅ Normal Operations (No Crisis)")
    
    print("\n" + "="*70 + "\n")
    
    return {
        "current_file": current_path,
        "baseline_file": baseline_path,
        "status_file": status_path,
        "total_records": len(final_df),
        "regions": len(SUPPLIER_NETWORK),
        "suppliers": len(supplier_status_map),
        "spike_region": spike_region,
        "spike_magnitude": spike_magnitude
    }


def reset_to_baseline():
    """
    Restore global data to baseline (normal operations).
    
    Copies the baseline file to current and resets supplier status to normal.
    Useful for resetting after testing crisis scenarios.
    
    Returns:
        bool: True if reset successful, False otherwise
    """
    import shutil
    
    baseline_path = "data/global_sales_baseline.csv"
    current_path = "data/global_sales_current.csv"
    
    if not os.path.exists(baseline_path):
        print("❌ Baseline file not found. Generate baseline first:")
        print("   generate_global_data()")
        return False
    
    try:
        # Copy baseline to current
        shutil.copy(baseline_path, current_path)
        print(f"✅ Data reset to baseline")
        print(f"   {baseline_path} → {current_path}")
        
        # Reset status to normal (regenerate with no crisis)
        generate_global_data(
            spike_region=None,
            spike_magnitude=1.0,
            impacted_supplier=None
        )
        
        return True
        
    except Exception as e:
        print(f"❌ Reset failed: {str(e)}")
        return False


if __name__ == "__main__":
    # Run default single-region crisis scenario
    main()
    
    # Optionally, also generate global multi-region baseline
    # Uncomment below to create global data on script run
    # print("\n" + "="*70)
    # print("BONUS: Generating Global Multi-Region Data")
    # print("="*70)
    # generate_global_data()
