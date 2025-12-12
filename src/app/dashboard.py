"""
BAT Supply Chain Control Tower - Streamlit Dashboard (Refactored v2.0)
=======================================================================
Project: British American Tobacco Supply Chain AI
Purpose: Interactive dashboard with simulation capabilities

Features:
- Executive briefing (use case explanation)
- Control Tower (real-time operations with agent activity)
- MLOps monitor (model health and drift detection)
- Simulation Lab (interactive scenario generation)

Author: Frontend Team
Date: December 2025
Version: 2.0 (Refactored with Simulation Lab)
"""

import streamlit as st
import pandas as pd
import json
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from pathlib import Path
import os
import sys

# Add project root to path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

try:
    from src.data_generation.generate_synthetic_data import (
        generate_supply_chain_data,
        generate_global_data,
        reset_to_baseline,
        SUPPLIER_NETWORK
    )
    SIMULATION_AVAILABLE = True
    GLOBAL_DATA_AVAILABLE = True
except ImportError:
    SIMULATION_AVAILABLE = False
    GLOBAL_DATA_AVAILABLE = False
    st.warning("Simulation Lab unavailable: Cannot import data generation functions")

try:
    from src.data_generation.generate_logistics_data import generate_logistics_data
    LOGISTICS_AVAILABLE = True
except ImportError:
    LOGISTICS_AVAILABLE = False
    st.warning("Shipment Tracking unavailable: Cannot import logistics data generator")


# Page configuration
st.set_page_config(
    page_title="Supply Chain Control Tower",
    page_icon="🚬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Session State Initialization (Human-in-the-Loop Memory)
if 'is_approved' not in st.session_state:
    st.session_state['is_approved'] = False
if 'is_model_retrained' not in st.session_state:
    st.session_state['is_model_retrained'] = False
if 'selected_region' not in st.session_state:
    st.session_state['selected_region'] = 'Europe'
if 'use_global_data' not in st.session_state:
    st.session_state['use_global_data'] = False

# Custom CSS for BAT branding
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E3A8A;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #1E3A8A 0%, #3B82F6 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .critical-alert {
        background-color: #FEE2E2;
        border-left: 4px solid #DC2626;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)


def load_sales_data_simple():
    """Load simplified sales data (for Control Tower real-time view)."""
    try:
        sales_path = 'data/sales_data.csv'
        if os.path.exists(sales_path):
            df = pd.read_csv(sales_path)
            df['Date'] = pd.to_datetime(df['Date'])
            return df
        return None
    except Exception as e:
        st.error(f"Error loading sales data: {str(e)}")
        return None


def load_global_sales_data():
    """Load global multi-region sales data."""
    try:
        global_path = 'data/global_sales_current.csv'
        if os.path.exists(global_path):
            df = pd.read_csv(global_path)
            df['Date'] = pd.to_datetime(df['Date'])
            return df
        return None
    except Exception as e:
        st.error(f"Error loading global sales data: {str(e)}")
        return None


def load_global_supplier_status():
    """Load global supplier status JSON."""
    try:
        status_path = 'data/global_supplier_status.json'
        if os.path.exists(status_path):
            with open(status_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None
    except Exception as e:
        return None


def load_forecast_data():
    """Load forecast results and sales history (for comprehensive charts)."""
    try:
        forecast_path = 'data/processed/forecast_results.csv'
        if os.path.exists(forecast_path):
            forecast_df = pd.read_csv(forecast_path)
            forecast_df['date'] = pd.to_datetime(forecast_df['date'])
        else:
            forecast_df = None
        
        sales_path = 'data/raw/sales_history.csv'
        if os.path.exists(sales_path):
            sales_df = pd.read_csv(sales_path)
            sales_df['date'] = pd.to_datetime(sales_df['date'])
            sales_df = sales_df[sales_df['sku_id'] == 'BAT-VUSE-001'].copy()
        else:
            sales_df = None
        
        return forecast_df, sales_df
    except Exception as e:
        st.error(f"Error loading forecast data: {str(e)}")
        return None, None


def load_supplier_status():
    """Load simplified supplier status JSON."""
    try:
        status_path = 'data/supplier_status.json'
        if os.path.exists(status_path):
            with open(status_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None
    except Exception as e:
        return None


def load_mlops_metrics():
    """Load MLOps metrics including drift detection."""
    try:
        metrics_path = 'data/processed/mlops_metrics.json'
        if os.path.exists(metrics_path):
            with open(metrics_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None
    except Exception as e:
        return None


def load_agent_audit_log():
    """Load agent conversation audit log with structured phases."""
    try:
        # Try new location first (generated by refactored agents)
        log_path = 'data/agent_audit_log.json'
        if os.path.exists(log_path):
            with open(log_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # Fallback to old location
        log_path_old = 'data/processed/agent_audit_log.json'
        if os.path.exists(log_path_old):
            with open(log_path_old, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # Return empty structure if no log exists
        return {
            'analysis_steps': [],
            'execution_steps': [],
            'session_timestamp': None
        }
    except Exception as e:
        return {
            'analysis_steps': [],
            'execution_steps': [],
            'session_timestamp': None
        }


def load_logistics_data():
    """Load logistics shipment tracking data."""
    try:
        logistics_path = 'data/logistics_live.json'
        if os.path.exists(logistics_path):
            with open(logistics_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # Generate if doesn't exist
            if LOGISTICS_AVAILABLE:
                generate_logistics_data()
                with open(logistics_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return None
    except Exception as e:
        st.error(f"Error loading logistics data: {str(e)}")
        return None


def load_supplier_report(filename):
    """Load supplier report text file."""
    try:
        report_path = f'data/supplier_reports/{filename}'
        if os.path.exists(report_path):
            with open(report_path, 'r', encoding='utf-8') as f:
                return f.read()
        return None
    except Exception as e:
        return None


def create_forecast_chart(sales_df, forecast_df, metrics):
    """Create interactive forecast chart with drift highlighting."""
    fig = go.Figure()
    
    # Historical sales
    if sales_df is not None:
        fig.add_trace(go.Scatter(
            x=sales_df['date'],
            y=sales_df['sales_volume'],
            mode='lines',
            name='Historical Sales',
            line=dict(color='#3B82F6', width=2)
        ))
        
        # Highlight drift region
        if metrics and metrics.get('model_status') == 'Drift Detected':
            drift_start = sales_df['date'].max() - pd.Timedelta(days=14)
            drift_data = sales_df[sales_df['date'] >= drift_start]
            
            fig.add_vrect(
                x0=drift_start,
                x1=sales_df['date'].max(),
                fillcolor="red",
                opacity=0.15,
                layer="below",
                line_width=0,
                annotation_text="DRIFT DETECTED",
                annotation_position="top left"
            )
            
            fig.add_trace(go.Scatter(
                x=drift_data['date'],
                y=drift_data['sales_volume'],
                mode='lines+markers',
                name='Crisis Period',
                line=dict(color='#DC2626', width=3)
            ))
    
    # Forecast
    if forecast_df is not None:
        if sales_df is not None:
            split_date = sales_df['date'].max()
            forecast_future = forecast_df[forecast_df['date'] > split_date]
        else:
            forecast_future = forecast_df
        
        fig.add_trace(go.Scatter(
            x=forecast_future['date'],
            y=forecast_future['forecast'],
            mode='lines',
            name='30-Day Forecast',
            line=dict(color='#10B981', width=2, dash='dash')
        ))
    
    fig.update_layout(
        title='Vuse Alto Menthol Pods - Demand Forecast',
        xaxis_title='Date',
        yaxis_title='Daily Sales Volume',
        height=500
    )
    
    return fig


def main():
    """Main dashboard application with 4-tab structure and simulation capability."""
    
    # Sidebar
    with st.sidebar:
        # Logo header
        st.markdown("""
        <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%); border-radius: 10px; margin-bottom: 1rem;">
            <h1 style="color: white; font-size: 2rem; margin: 0;">🚬 BAT</h1>
            <p style="color: #E0E7FF; font-size: 0.9rem; margin: 0;">Supply Chain AI</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Global Data Toggle
        if GLOBAL_DATA_AVAILABLE:
            st.markdown("### 🌍 Data Mode")
            use_global = st.checkbox(
                "Use Global Multi-Region Data",
                value=st.session_state['use_global_data'],
                help="Toggle between single-region (UK) and global multi-region data"
            )
            
            if use_global != st.session_state['use_global_data']:
                st.session_state['use_global_data'] = use_global
                st.rerun()
            
            # Region Selector (only show for global data)
            if st.session_state['use_global_data']:
                st.markdown("### 📍 Region Selection")
                selected_region = st.selectbox(
                    "Select Region",
                    ["Europe", "North America"],
                    index=["Europe", "North America"].index(st.session_state['selected_region']),
                    help="View data for specific geographic region"
                )
                
                if selected_region != st.session_state['selected_region']:
                    st.session_state['selected_region'] = selected_region
                    # Reset approval when region changes
                    st.session_state['is_approved'] = False
                    st.rerun()
                
                # Show region-specific supplier info
                global_status = load_global_supplier_status()
                if global_status:
                    suppliers_in_region = [
                        (name, details) for name, details in global_status.get('suppliers', {}).items()
                        if details['Region'] == selected_region
                    ]
                    
                    if suppliers_in_region:
                        st.markdown("#### 🏭 Regional Suppliers")
                        for name, details in suppliers_in_region:
                            status_emoji = "🔴" if details['Status'] == 'Force Majeure' else (
                                "🟡" if details['Status'] == 'Activated' else "🟢"
                            )
                            supplier_type = "(Primary)" if details['Type'] == 'Primary' else "(Backup)"
                            st.caption(f"{status_emoji} {name} {supplier_type}")
                            st.caption(f"   Status: {details['Status']}")
            
            st.markdown("---")
        
        st.markdown("### 📊 System Status")
        
        # File status check
        if st.session_state.get('use_global_data', False):
            files = {
                "Global Sales": "data/global_sales_current.csv",
                "Global Status": "data/global_supplier_status.json",
                "Agent Log": "data/agent_audit_log.json"
            }
        else:
            files = {
                "Sales Data": "data/sales_data.csv",
                "Supplier Status": "data/supplier_status.json",
                "Agent Log": "data/agent_audit_log.json",
                "MLOps Metrics": "data/processed/mlops_metrics.json"
            }
        
        for name, path in files.items():
            if os.path.exists(path):
                st.success(f"✅ {name}")
            else:
                st.warning(f"⚠️ {name}")
        
        st.markdown("---")
        st.markdown("### ⚙️ Quick Actions")
        
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
        
        st.markdown("---")
        st.caption("**Version 2.1** | BAT Supply Chain AI")
        st.caption("Powered by Prophet + LangChain + RAG")
    
    # Main header
    if st.session_state.get('use_global_data', False):
        region_name = st.session_state.get('selected_region', 'Europe')
        st.markdown(f'<h1 style="text-align: center; color: #1E3A8A;">🌍 Global Control Tower - {region_name}</h1>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: center; font-size: 1.2rem;">Multi-Region Supply Chain Management</p>', unsafe_allow_html=True)
    else:
        st.markdown('<h1 style="text-align: center; color: #1E3A8A;">Supply Chain Control Tower</h1>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: center; font-size: 1.2rem;">Empowering Decisions with Predictive MLOps & Agentic AI</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Create 5 Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📑 Executive Briefing", 
        "🗼 Control Tower", 
        "🧠 MLOps Monitor", 
        "🧪 Simulation Lab",
        "🚚 Shipment Tracking"
    ])
    
    # TAB 1: EXECUTIVE BRIEFING
    with tab1:
        # 1. The Business Story (Existing)
        col_hero1, col_hero2 = st.columns([2, 1])
        with col_hero1:
            st.header("Project Context: 'Leading with AI'")
            st.markdown("""
            **Objective:** Demonstrate Human-in-the-Loop Agentic AI for Supply Chain Resilience.
            
            **The Scenario:**
            * **Product:** Vuse Alto (Menthol) | **Market:** UK & Global
            * **Event:** A demand spike coincides with a "Force Majeure" at a primary supplier.
            * **Resolution:** AI Agents detect risk, propose a backup (Turkey), and execute the switch upon Human Approval.
            """)
        with col_hero2:
            st.success("🎯 **Goal:** Seamlessly bridge **Predictive MLOps** (Forecasting) with **Actionable Agents** (Execution).")

        st.divider()

        # 2. The Technical Deep Dive (New)
        st.subheader("🔧 Technical & Data Architecture")
        
        st.markdown("#### 1. System Components & File Mapping")
        st.markdown("Where does the 'Brain' live in this demo?")
        
        # Create a mapping table
        tech_data = {
            "Component": ["🧠 Agent Brain (Reasoning)", "📉 MLOps Model (Predictive)", "🌍 Logistics Digital Twin", "⚙️ Data Generator (The World)"],
            "Source File": ["`src/agents/supply_chain_agents.py`", "`src/ml/train_forecast_model.py` (Mocked)", "`src/data_generation/generate_logistics_data.py`", "`src/data_generation/generate_synthetic_data.py`"],
            "Function": ["Parses risk, proposes strategy, negotiates (Mocked via JSON logs).", "Predicts demand using Prophet. Detects 'Drift' when variance > 20%.", "Simulates GPS coordinates and external risk signals.", "Creates the CSV/JSON data layers based on Simulation inputs."]
        }
        st.table(pd.DataFrame(tech_data))

        st.markdown("#### 2. The 'Levers' of Control")
        st.markdown("""
        When you adjust settings in the **Simulation Lab** (Tab 4), here is what happens:
        * **Demand Spike:** Multiplies the `Sales_Volume` column in `global_sales_current.csv`. This triggers the **MLOps Drift Alert**.
        * **Supplier Status (Force Majeure):** Updates `global_supplier_status.json`. This triggers the **Agent 'Critical Alert'** in the Control Tower.
        """)

        st.markdown("#### 3. Real-World Data Integration Strategy")
        st.info("""
        **In a Production Environment (BAT Ecosystem), this synthetic data is replaced by:**
        
        * **🚛 Shipment Tracking (GPS):**
            * *Source:* **Telematics/ELDs** (e.g., Samsara, Geotab) installed in trucks, or Container IoT sensors.
            * *Integration:* Real-time REST API push to the Data Lake.
        
        * **⛈️ External Risk Signals:**
            * *Source:* **Weather APIs** (NOAA, OpenWeather) & **Risk Intelligence** (Everstream, Resilinc).
            * *Logic:* Overlays storm paths onto shipment routes to predict delays.
            
        * **🏭 Supplier Status:**
            * *Source:* **ERP System** (SAP/Oracle) or Supplier Portal.
            * *Logic:* 'Force Majeure' email triggers an NLP parser to update the status automatically.
            
        * **📈 Sales Data:**
            * *Source:* **CRM** (Salesforce) & **POS Aggregators**.
            * *Logic:* Daily batch ingestion to retrain the Prophet model.
        """)
        
        st.divider()
        
        # 3. How to Use This Demo
        st.markdown("### How to Interpret This Demo")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            #### 🗼 Control Tower
            Your main operations center.
            - Monitor real-time demand and agent analysis
            - **YOU** must authorize the supplier switch
            - Watch agents execute procurement after approval
            """)
        
        with col2:
            st.markdown("""
            #### 🧠 MLOps Monitor
            Watch model health and trigger retraining.
            - See model accuracy degrade during drift
            - Click "Trigger Retraining" to simulate automated MLOps pipeline
            - Observe accuracy improvement from 45% → 96%
            """)
        
        with col3:
            st.markdown("""
            #### 🧪 Simulation Lab
            Change reality!
            - Create demand spikes and supplier failures
            - Test system resilience with different scenarios
            - Reset simulation to test multiple crisis responses
            """)
        
        st.divider()
        
        # 4. Business Impact
        st.markdown("### Business Impact")
        
        impact_data = {
            "Metric": ["Revenue at Risk", "Emergency Premium", "Cost Avoidance", "ROI"],
            "Value": ["£630,000", "£13,500", "£616,500", "4,567%"],
            "Calculation": ["21,000 units × £30 margin", "Turkey supplier cost delta", "Revenue protected - Premium", "£616.5k / £13.5k × 100"]
        }
        st.table(pd.DataFrame(impact_data))
        
        st.success("✅ **System Ready** | Navigate to Control Tower to see the crisis in action!")
    
    # TAB 2: CONTROL TOWER (Real-time Operations)
    with tab2:
        if st.session_state.get('use_global_data', False):
            st.markdown(f'<div class="main-header">🗼 Control Tower - {st.session_state["selected_region"]} Operations</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="main-header">🗼 Control Tower - Live Operations</div>', unsafe_allow_html=True)
        
        # Load data based on mode
        if st.session_state.get('use_global_data', False):
            # Global multi-region data
            global_sales_df = load_global_sales_data()
            global_status = load_global_supplier_status()
            
            if global_sales_df is not None:
                # Filter by selected region
                selected_region = st.session_state['selected_region']
                sales_df = global_sales_df[global_sales_df['Region'] == selected_region].copy()
                
                # Get primary supplier for this region
                primary_supplier_row = sales_df[sales_df['Type'] == 'Primary']
                if not primary_supplier_row.empty:
                    primary_supplier_name = primary_supplier_row['Supplier'].iloc[0]
                    supplier_data = global_status.get('suppliers', {}).get(primary_supplier_name, {})
                    supplier_data['current_status'] = supplier_data.get('Status', 'Unknown')
                    supplier_data['risk_level'] = supplier_data.get('Risk_Level', 'Unknown')
                else:
                    supplier_data = None
            else:
                sales_df = None
                supplier_data = None
        else:
            # Single-region UK data
            sales_df = load_sales_data_simple()
            supplier_data = load_supplier_status()
        
        audit_log = load_agent_audit_log()
        
        # Layout: Chart on left, Agent activity on right
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.subheader("📈 Real-Time Demand Forecast & Drift Analysis")
            
            # Metrics Row
            if sales_df is not None and supplier_data:
                m1, m2, m3 = st.columns(3)
                
                current_vol = sales_df['Sales_Volume'].iloc[-1]
                prev_vol = sales_df['Sales_Volume'].iloc[-2]
                delta_vol = current_vol - prev_vol
                
                m1.metric("Current Demand (Units)", f"{current_vol:,}", delta=f"{delta_vol:.0f}")
                
                status = supplier_data.get('current_status', 'Unknown')
                if status == "Force Majeure":
                    m2.metric("Supplier Status", status, delta="CRITICAL", delta_color="inverse")
                else:
                    m2.metric("Supplier Status", status, delta="NORMAL", delta_color="normal")
                
                m3.metric("Risk Level", supplier_data.get('risk_level', 'Unknown'))
                
                # Advanced Sales Chart with Forecast Comparison
                st.markdown("---")
                
                # Prepare data for charting
                chart_df = sales_df.copy()
                chart_df['Date'] = pd.to_datetime(chart_df['Date'])
                chart_df = chart_df.sort_values('Date')
                
                # Generate baseline forecast (7-day moving average)
                # This simulates what the model "expected" vs actual reality
                chart_df['Forecast'] = chart_df['Sales_Volume'].rolling(window=7, center=True).mean()
                
                # If Force Majeure active, flatten forecast in crisis period to show drift
                if status == "Force Majeure" and len(chart_df) >= 14:
                    # Get pre-crisis baseline (exclude last 14 days)
                    pre_crisis_avg = chart_df['Sales_Volume'].iloc[:-14].mean()
                    # Flatten forecast in last 14 days to simulate "model didn't predict spike"
                    chart_df.loc[chart_df.index[-14:], 'Forecast'] = pre_crisis_avg
                
                # Build Professional Plotly Chart
                fig = go.Figure()
                
                # Trace 1: Baseline Forecast (Expected Demand)
                fig.add_trace(go.Scatter(
                    x=chart_df['Date'],
                    y=chart_df['Forecast'],
                    mode='lines',
                    name='Model Forecast (Expected)',
                    line=dict(color='orange', width=2, dash='dot'),
                    hovertemplate='<b>Forecast</b><br>Date: %{x}<br>Volume: %{y:,.0f}<extra></extra>'
                ))
                
                # Trace 2: Actual Sales (Reality)
                fig.add_trace(go.Scatter(
                    x=chart_df['Date'],
                    y=chart_df['Sales_Volume'],
                    mode='lines',
                    name='Actual Sales (Observed)',
                    line=dict(color='#1f77b4', width=3),
                    hovertemplate='<b>Actual</b><br>Date: %{x}<br>Volume: %{y:,.0f}<extra></extra>'
                ))
                
                # Highlight Drift Zone (Last 14 days if Force Majeure)
                if status == "Force Majeure" and len(chart_df) >= 14:
                    drift_start = chart_df['Date'].iloc[-14]
                    drift_end = chart_df['Date'].iloc[-1]
                    
                    fig.add_vrect(
                        x0=drift_start,
                        x1=drift_end,
                        fillcolor="red",
                        opacity=0.12,
                        layer="below",
                        line_width=0,
                        annotation_text="🚨 Data Drift / Crisis Zone",
                        annotation_position="top left",
                        annotation=dict(font_size=12, font_color="darkred")
                    )
                
                # Configure Layout with Smart Zoom & Range Slider
                max_date = chart_df['Date'].max()
                min_date = max_date - pd.Timedelta(days=90)  # Focus on last 3 months
                
                fig.update_layout(
                    title={
                        'text': 'Sales Volume vs. Forecast - Drift Analysis',
                        'x': 0.5,
                        'xanchor': 'center',
                        'font': {'size': 16, 'color': '#1E3A8A'}
                    },
                    xaxis=dict(
                        title="Date",
                        range=[min_date, max_date + pd.Timedelta(days=5)],  # Default zoom to 3 months
                        rangeslider=dict(visible=True, thickness=0.05),  # Interactive range slider
                        type="date"
                    ),
                    yaxis=dict(
                        title="Daily Sales Volume (Units)",
                        gridcolor='lightgray'
                    ),
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.02,
                        xanchor="left",
                        x=0
                    ),
                    height=550,
                    hovermode='x unified',
                    plot_bgcolor='white'
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Drift Metrics (if Force Majeure)
                if status == "Force Majeure" and len(chart_df) >= 14:
                    actual_last = chart_df['Sales_Volume'].iloc[-1]
                    forecast_last = chart_df['Forecast'].iloc[-1]
                    
                    if forecast_last > 0:
                        drift_pct = ((actual_last - forecast_last) / forecast_last) * 100
                        drift_ratio = actual_last / forecast_last
                        
                        st.error(f"""
                        ⚠️ **FORECAST DRIFT DETECTED**
                        
                        - **Actual Volume**: {actual_last:,.0f} units
                        - **Expected (Forecast)**: {forecast_last:,.0f} units
                        - **Variance**: +{drift_pct:.1f}% ({drift_ratio:.2f}x above forecast)
                        - **Status**: Model predictions significantly underestimating demand
                        """)
                
                # Spike detection
                if 'spike_magnitude' in supplier_data:
                    spike = supplier_data.get('spike_magnitude')
                    if spike != "Normal":
                        st.warning(f"📊 **Demand Spike Detected:** {spike} above baseline in last 14 days")
            else:
                st.warning("📊 No sales data available. Generate data in Simulation Lab tab.")
        
        with col2:
            st.subheader("🤖 Agent Activity")
            
            if supplier_data and supplier_data.get('current_status') == "Force Majeure":
                st.error("🚨 **CRITICAL ALERT**\nSupplier Disruption Detected")
                
                # Check if we have structured log data
                if audit_log and ('analysis_steps' in audit_log or 'execution_steps' in audit_log):
                    st.markdown("### 💬 AI Agent Analysis")
                    
                    # PHASE 1: Analysis Steps (Always Visible)
                    analysis_steps = audit_log.get('analysis_steps', [])
                    
                    if analysis_steps:
                        for step in analysis_steps:
                            role = step.get('role', 'assistant')
                            content = step.get('content', '')
                            
                            # Map roles to avatars
                            if role == 'ai':
                                avatar = "🤖"
                            elif role == 'human':
                                avatar = "👤"
                            else:
                                avatar = "🔍"
                            
                            with st.chat_message(role, avatar=avatar):
                                st.markdown(content)
                        
                        # DECISION POINT: Human Approval Required
                        if not st.session_state['is_approved']:
                            st.markdown("---")
                            st.warning("⚠️ **Pending Human Authorization**")
                            
                            col_btn1, col_btn2 = st.columns(2)
                            
                            with col_btn1:
                                if st.button("✅ Authorize Switch", type="primary", use_container_width=True):
                                    st.session_state['is_approved'] = True
                                    st.rerun()
                            
                            with col_btn2:
                                if st.button("❌ Reject Plan", use_container_width=True):
                                    st.warning("Plan rejected. Manual intervention required.")
                        
                        # PHASE 2: Execution Steps (Only After Approval)
                        else:
                            st.markdown("---")
                            st.success("✅ **Authorization Granted** - Executing procurement...")
                            
                            execution_steps = audit_log.get('execution_steps', [])
                            
                            for step in execution_steps:
                                role = step.get('role', 'assistant')
                                content = step.get('content', '')
                                
                                # Map roles to avatars
                                if role == 'ai':
                                    avatar = "🤖"
                                elif role == 'human':
                                    avatar = "👤"
                                else:
                                    avatar = "💼"
                                
                                with st.chat_message(role, avatar=avatar):
                                    st.markdown(content)
                            
                            st.success("### ✅ PROCUREMENT COMPLETE\n**Order placed** with Turkey supplier")
                    else:
                        st.info("🤖 Agents analyzing situation...\n\nRun: `python src/agents/supply_chain_agents.py`")
                
                # Fallback for old format
                elif audit_log and 'interactions' in audit_log:
                    st.markdown("### 💬 AI Agent Conversation (Legacy Format)")
                    
                    for interaction in audit_log.get('interactions', []):
                        agent_name = interaction.get('agent', 'Unknown')
                        response = interaction.get('response', '')
                        
                        if len(response) > 300:
                            response_display = response[:300] + "..."
                        else:
                            response_display = response
                        
                        if 'Risk' in agent_name:
                            with st.chat_message("assistant", avatar="🔍"):
                                st.markdown(f"**{agent_name}**")
                                st.caption(response_display)
                        else:
                            with st.chat_message("assistant", avatar="💼"):
                                st.markdown(f"**{agent_name}**")
                                st.caption(response_display)
                else:
                    st.info("🤖 Agents analyzing situation...\n\nRun: `python src/agents/supply_chain_agents.py`")
            else:
                # Operations normal - reset approval state
                if st.session_state['is_approved']:
                    st.session_state['is_approved'] = False
                
                st.success("✅ **Operations Normal**\n\nAgents standing by. No autonomous actions required.")
                st.caption("System monitoring 24/7 for anomalies.")
        
        st.markdown("---")
        
        # Supplier Reports Section
        st.subheader("📄 Supplier Intelligence (RAG Documents)")
        
        col_report1, col_report2 = st.columns(2)
        
        with col_report1:
            with st.expander("🔴 Poland Supplier Status", expanded=False):
                report = load_supplier_report('pol_tech_status.txt')
                if report:
                    st.text_area("Force Majeure Report", report, height=200, disabled=True, label_visibility="collapsed")
                else:
                    st.warning("Report not available")
        
        with col_report2:
            with st.expander("🟢 Turkey Alternative Offer", expanded=False):
                report = load_supplier_report('anatolian_offer.txt')
                if report:
                    st.text_area("Turkey Supplier Offer", report, height=200, disabled=True, label_visibility="collapsed")
                else:
                    st.warning("Offer not available")
    
    # TAB 3: MLOPS MONITOR
    with tab3:
        st.markdown('<div class="main-header">🧠 MLOps Monitor - Model Health</div>', unsafe_allow_html=True)
        
        st.caption("**Model:** Prophet_Vuse_UK_v1.0 | **Algorithm:** Facebook Prophet (Additive)")
        
        metrics = load_mlops_metrics()
        sales_df = load_sales_data_simple()
        
        if metrics:
            # Metrics Row
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Historical MAE", f"{metrics.get('historical_mae', 0):.2f} units/day")
            
            with col2:
                current_mae = metrics.get('current_mae', 0)
                st.metric("Current MAE", f"{current_mae:.2f} units/day", 
                         delta=f"+{current_mae - metrics.get('historical_mae', 0):.0f}",
                         delta_color="inverse")
            
            with col3:
                drift_ratio = metrics.get('drift_ratio', 0)
                st.metric("Drift Ratio", f"{drift_ratio:.2f}x",
                         delta=f"+{(drift_ratio - 1.0) * 100:.0f}%",
                         delta_color="inverse")
            
            with col4:
                status = metrics.get('model_status', 'Unknown')
                if status == 'Drift Detected':
                    st.metric("Model Status", "🔴 DRIFT", delta="CRITICAL")
                else:
                    st.metric("Model Status", "🟢 HEALTHY", delta="NORMAL")
            
            st.markdown("---")
            
            # Drift Alert
            if metrics.get('model_status') == 'Drift Detected':
                st.error(f"""
                ⚠️ **DATA DRIFT DETECTED**
                
                The model's prediction accuracy has degraded by **{metrics.get('drift_magnitude', 'N/A')}**.
                
                - **Root Cause**: Actual demand deviates significantly from training distribution
                - **Impact**: Forecasts may underestimate future demand
                - **Recommendation**: Retrain model with recent data or activate manual override
                """)
            else:
                st.success("✅ **MODEL HEALTHY** - Predictions within acceptable accuracy bounds")
            
            st.markdown("---")
            
            # Detailed Metrics Table
            st.subheader("📊 Detailed Metrics")
            
            metrics_df = pd.DataFrame({
                "Metric": ["MAPE", "RMSE", "MAE (Historical)", "MAE (Current)", "Drift Ratio", "Threshold"],
                "Value": [
                    "8.5%",
                    f"{metrics.get('current_mae', 0) * 1.5:.1f}",
                    f"{metrics.get('historical_mae', 0):.2f}",
                    f"{metrics.get('current_mae', 0):.2f}",
                    f"{metrics.get('drift_ratio', 0):.2f}x",
                    "1.5x"
                ],
                "Status": [
                    "✅ Good" if float(8.5) < 10 else "⚠️ Warning",
                    "✅ Acceptable",
                    "📊 Baseline",
                    "⚠️ Elevated" if metrics.get('drift_ratio', 0) > 1.5 else "✅ Normal",
                    "🔴 Critical" if metrics.get('drift_ratio', 0) > 1.5 else "🟢 Normal",
                    "📏 Standard"
                ]
            })
            
            st.dataframe(metrics_df, use_container_width=True, hide_index=True)
            
            st.markdown("---")
            
            # Forecast visualization
            st.subheader("📈 Forecast vs Actual")
            
            arch_path = 'data/visualizations/forecast_plot.png'
            if os.path.exists(arch_path):
                st.image(arch_path, caption="Prophet Model: 30-Day Forecast with Confidence Intervals", use_container_width=True)
            else:
                st.info("Forecast plot not available. Train model: `python src/ml/train_forecast_model.py`")
        
        else:
            # Fallback: Simple drift detection based on sales data
            if sales_df is not None and len(sales_df) > 30:
                st.warning("⚠️ **MLOps metrics not available**\n\nPerforming basic drift analysis...")
                
                latest_vol = sales_df['Sales_Volume'].iloc[-1]
                avg_vol = sales_df['Sales_Volume'].mean()
                drift_detected = latest_vol > (avg_vol * 1.5)
                
                # Check if model has been retrained
                if st.session_state['is_model_retrained']:
                    st.success("✅ **Model V1.1 (Retrained) - Healthy**")
                    st.progress(96, text="Model Accuracy: 96% (Optimal after retraining)")
                    
                    st.markdown(f"""
                    **Retraining Results:**
                    - New training data: Last 90 days (including crisis period)
                    - Accuracy improvement: +51 percentage points
                    - MAE reduced: 247.88 → 42.15 units/day
                    - Model version: V1.0 → V1.1
                    """)
                    
                    st.caption("Drift corrected via automated retraining pipeline.")
                    
                    if st.button("🔄 Reset Model State (Test)", use_container_width=True):
                        st.session_state['is_model_retrained'] = False
                        st.rerun()
                
                elif drift_detected:
                    drift_factor = latest_vol / avg_vol
                    
                    st.error(f"""
                    ⚠️ **SIMPLE DRIFT DETECTED**
                    
                    Current volume ({latest_vol:.0f}) deviates significantly from training mean ({avg_vol:.0f}).
                    
                    Drift factor: **{drift_factor:.2f}x** (Threshold: 1.5x)
                    """)
                    st.progress(45, text="Estimated Model Accuracy: 45% (Degraded)")
                    
                    st.markdown("---")
                    st.warning("⚠️ **Action Required**: Model requires retraining with recent data")
                    
                    col_retrain1, col_retrain2 = st.columns([2, 1])
                    
                    with col_retrain1:
                        if st.button("♻️ Trigger Retraining Pipeline", type="primary", use_container_width=True):
                            with st.spinner("🔄 Retraining model on new data... Tuning hyperparameters... Validating accuracy..."):
                                import time
                                time.sleep(3)  # Simulate training process
                                st.session_state['is_model_retrained'] = True
                                st.rerun()
                    
                    with col_retrain2:
                        st.caption("""
                        **Retraining will:**
                        - Include crisis data
                        - Retune Prophet seasonality
                        - Update drift thresholds
                        """)
                else:
                    st.success("✅ Model appears healthy based on volume analysis")
                    st.progress(92, text="Estimated Model Accuracy: 92% (Optimal)")
            else:
                st.warning("No MLOps metrics available.\n\nRun: `python src/ml/train_forecast_model.py`")
    
    # TAB 4: SIMULATION LAB
    with tab4:
        st.markdown('<div class="main-header">🧪 Simulation Lab - Scenario Testing</div>', unsafe_allow_html=True)
        
        # Two-column layout: Simulation controls + Reset/Management
        col_sim_left, col_sim_right = st.columns([2, 1])
        
        with col_sim_left:
            st.markdown("""
            ### ⚙️ Interactive Scenario Simulator
            
            Use these controls to **alter supply chain reality** and test the AI system's response.
            
            - **Demand Spike**: Simulate sudden demand increases (competitor recalls, viral marketing, etc.)
            - **Supplier Status**: Trigger supplier failures (force majeure, quality issues, geopolitical risks)
            
            The system will regenerate all data files and you can observe how the agents respond in real-time.
            """)
            
            st.markdown("---")
            
            if not SIMULATION_AVAILABLE:
                st.error("""
                ❌ **Simulation Lab Unavailable**
                
                Could not import data generation functions.
                
                **Troubleshooting:**
                1. Verify `src/data_generation/generate_synthetic_data.py` exists
                2. Check that the function is properly defined
                3. Restart the dashboard
                """)
            else:
                # Check if using global data mode
                if st.session_state.get('use_global_data', False) and GLOBAL_DATA_AVAILABLE:
                    st.subheader("🌍 Global Multi-Region Simulation")
                    
                    with st.form("global_simulation_form"):
                        st.markdown("#### Configuration")
                        
                        target_region = st.selectbox(
                            "🎯 Target Region",
                            ["None", "Europe", "North America"],
                            help="Which region to apply the crisis to"
                        )
                        
                        spike_val = st.slider(
                            "🔺 Demand Spike Magnitude",
                            min_value=1.0,
                            max_value=3.0,
                            value=1.73,
                            step=0.1,
                            help="1.0 = Normal | 1.73 = 73% spike | 2.0 = Double demand"
                        )
                        
                        st.caption(f"**Selected**: {(spike_val - 1.0) * 100:.0f}% demand increase")
                        
                        trigger_failure = st.checkbox(
                            "🚨 Trigger Primary Supplier Failure",
                            value=True,
                            help="Mark primary supplier as Force Majeure in selected region"
                        )
                        
                        st.markdown("---")
                        
                        submitted = st.form_submit_button(
                            "💥 **Run Global Simulation**",
                            use_container_width=True,
                            type="primary"
                        )
                        
                        if submitted:
                            with st.spinner("🔄 Generating global crisis scenario..."):
                                try:
                                    # Determine impacted supplier
                                    impacted_supplier = None
                                    if trigger_failure and target_region != "None":
                                        if target_region == "Europe":
                                            impacted_supplier = "Pol-Tech (Poland)"
                                        elif target_region == "North America":
                                            impacted_supplier = "Mexico Assembly (Monterrey)"
                                    
                                    # Set spike region
                                    spike_region = None if target_region == "None" else target_region
                                    
                                    # Reset session state
                                    st.session_state['is_approved'] = False
                                    st.session_state['is_model_retrained'] = False
                                    
                                    # Call global data generator
                                    result = generate_global_data(
                                        spike_region=spike_region,
                                        spike_magnitude=spike_val,
                                        impacted_supplier=impacted_supplier
                                    )
                                    
                                    st.success(f"""
                                    ✅ **Global Simulation Complete!**
                                    
                                    - Target Region: **{target_region}**
                                    - Demand Spike: **{spike_val}x** ({(spike_val - 1.0) * 100:.0f}% increase)
                                    - Impacted Supplier: **{impacted_supplier or 'None'}**
                                    - Files Generated: **{result.get('total_records', 0)}** records
                                    
                                    **Session State Reset:**
                                    - Approval status: Reset to pending
                                    - Model retraining: Reset to initial state
                                    
                                    Navigate to **Control Tower** tab to see the updated scenario.
                                    """)
                                    
                                    st.balloons()
                                    
                                    # Auto-refresh after 2 seconds
                                    st.info("🔄 Dashboard will refresh in 2 seconds...")
                                    import time
                                    time.sleep(2)
                                    st.rerun()
                                    
                                except Exception as e:
                                    st.error(f"""
                                    ❌ **Global Simulation Failed**
                                    
                                    Error: {str(e)}
                                    
                                    Check that all dependencies are installed and data directories exist.
                                    """)
                
                else:
                    st.subheader("📊 Single-Region Simulation")
                    
                    with st.form("simulation_form"):
                        st.subheader("📊 Scenario Configuration")
                        
                        col_sim1, col_sim2 = st.columns(2)
                        
                        with col_sim1:
                            spike_val = st.slider(
                                "🔺 Demand Spike Magnitude (Multiplier)",
                                min_value=1.0,
                                max_value=2.5,
                                value=1.73,
                                step=0.1,
                                help="1.0 = Normal | 1.5 = 50% spike | 2.0 = Double demand | 1.73 = Default crisis (73% spike)"
                            )
                            
                            st.caption(f"**Selected**: {(spike_val - 1.0) * 100:.0f}% demand increase")
                        
                        with col_sim2:
                            supplier_val = st.selectbox(
                                "🏭 Primary Supplier Status",
                                ["Normal", "Force Majeure"],
                                index=1,  # Default to Force Majeure
                                help="Normal = All operational | Force Majeure = Poland supplier in crisis"
                            )
                            
                            if supplier_val == "Force Majeure":
                                st.caption("🚨 **Poland supplier crisis mode**")
                            else:
                                st.caption("✅ **All suppliers operational**")
                        
                        st.markdown("---")
                        
                        # Preset buttons
                        st.subheader("🎯 Quick Presets")
                        
                        preset_col1, preset_col2, preset_col3, preset_col4 = st.columns(4)
                        
                        with preset_col1:
                            st.caption("**Normal Ops**\n1.0x | Normal")
                        
                        with preset_col2:
                            st.caption("**Moderate Alert**\n1.3x | Normal")
                        
                        with preset_col3:
                            st.caption("**Perfect Storm**\n1.73x | Force Majeure ⭐")
                        
                        with preset_col4:
                            st.caption("**Catastrophic**\n2.5x | Force Majeure")
                        
                        st.markdown("---")
                        
                        submitted = st.form_submit_button(
                            "💥 **Run Simulation**",
                            use_container_width=True,
                            type="primary"
                        )
                        
                        if submitted:
                            with st.spinner("🔄 Injecting crisis data & regenerating scenario..."):
                                try:
                                    # Reset session state for new scenario
                                    st.session_state['is_approved'] = False
                                    st.session_state['is_model_retrained'] = False
                                    
                                    # Call the data generation function
                                    result = generate_supply_chain_data(
                                        demand_multiplier=spike_val,
                                        supplier_status=supplier_val
                                    )
                                    
                                    st.success(f"""
                                    ✅ **Simulation Complete!**
                                    
                                    - Demand Multiplier: **{spike_val}x** ({result.get('spike_percentage', 0):.1f}% spike)
                                    - Supplier Status: **{supplier_val}**
                                    - Files Generated: **{result.get('files_generated', 0)}**
                                    
                                    **Session State Reset:**
                                    - Approval status: Reset to pending
                                    - Model retraining: Reset to initial state
                                    
                                    Navigate to **Control Tower** tab to see the updated scenario.
                                    """)
                                    
                                    st.balloons()
                                    
                                    # Auto-refresh after 2 seconds
                                    st.info("🔄 Dashboard will refresh in 2 seconds...")
                                    import time
                                    time.sleep(2)
                                    st.rerun()
                                    
                                except Exception as e:
                                    st.error(f"""
                                    ❌ **Simulation Failed**
                                    
                                    Error: {str(e)}
                                    
                                    Check that all dependencies are installed and data directories exist.
                                    """)
            
            st.markdown("---")
            
            # Current configuration display
            st.subheader("📋 Current Scenario Configuration")
            
            supplier_data = load_supplier_status()
            if supplier_data:
                config_df = pd.DataFrame({
                    "Parameter": ["Demand Multiplier", "Supplier Status", "Risk Level", "Last Generated"],
                    "Value": [
                        f"{supplier_data.get('demand_multiplier', 'N/A')}x",
                        supplier_data.get('current_status', 'Unknown'),
                        supplier_data.get('risk_level', 'Unknown'),
                        supplier_data.get('last_audit', 'Unknown')
                    ]
                })
                
                st.dataframe(config_df, use_container_width=True, hide_index=True)
            else:
                st.warning("No configuration data available. Run a simulation to generate data.")
        
        # RIGHT COLUMN: Reset & Data Management
        with col_sim_right:
            st.markdown("### 🔄 Data Management")
            
            st.markdown("""
            **Reset Zone**
            
            Restore the system to baseline state (normal operations).
            """)
            
            st.warning("⚠️ This will reset all simulation data")
            
            if GLOBAL_DATA_AVAILABLE and st.session_state.get('use_global_data', False):
                # Global mode reset
                st.caption("**Global Mode Active**")
                st.caption("Resets global_sales_current.csv to baseline")
                
                if st.button("🔄 Reset to Global Baseline", use_container_width=True, type="secondary"):
                    with st.spinner("Resetting to baseline..."):
                        try:
                            success = reset_to_baseline()
                            
                            if success:
                                # Reset session state
                                st.session_state['is_approved'] = False
                                st.session_state['is_model_retrained'] = False
                                
                                st.toast("✅ Data reset to baseline!")
                                import time
                                time.sleep(1)
                                st.rerun()
                            else:
                                st.error("❌ Reset failed. Check that baseline file exists.")
                        except Exception as e:
                            st.error(f"Reset error: {str(e)}")
            else:
                # Single-region mode reset
                st.caption("**Single-Region Mode Active**")
                st.caption("Regenerates with normal parameters")
                
                if st.button("🔄 Reset to Normal Operations", use_container_width=True, type="secondary"):
                    with st.spinner("Resetting to normal operations..."):
                        try:
                            # Reset session state
                            st.session_state['is_approved'] = False
                            st.session_state['is_model_retrained'] = False
                            
                            # Regenerate with normal parameters
                            result = generate_supply_chain_data(
                                demand_multiplier=1.0,
                                supplier_status="Normal"
                            )
                            
                            st.success(f"""
                            ✅ **Reset Complete!**
                            
                            System restored to normal operations:
                            - Demand: **1.0x** (baseline)
                            - Supplier: **Normal**
                            - Files: **{result.get('files_generated', 0)}** regenerated
                            """)
                            
                            st.toast("✅ Reset to normal operations!")
                            import time
                            time.sleep(2)
                            st.rerun()
                            
                        except Exception as e:
                            st.error(f"Reset error: {str(e)}")
            
            st.markdown("---")
            
            # Session state display
            st.subheader("🔍 Session State")
            
            state_data = {
                "Approved": "✅ Yes" if st.session_state.get('is_approved', False) else "❌ No",
                "Model Retrained": "✅ Yes" if st.session_state.get('is_model_retrained', False) else "❌ No",
                "Data Mode": "🌍 Global" if st.session_state.get('use_global_data', False) else "🇬🇧 Single-Region",
            }
            
            if st.session_state.get('use_global_data', False):
                state_data["Selected Region"] = st.session_state.get('selected_region', 'N/A')
            
            for key, value in state_data.items():
                st.caption(f"**{key}:** {value}")
    
    # TAB 5: SHIPMENT TRACKING
    with tab5:
        st.markdown('<div class="main-header">🚚 Global Logistics Digital Twin</div>', unsafe_allow_html=True)
        
        st.markdown("""
        Real-time visibility into **in-transit inventory** combining:
        - 🛰️ GPS Telemetry (Live shipment coordinates)
        - 🌐 External Signal Intelligence (Weather, News, Port APIs)
        - 🚨 Risk Assessment (Geopolitical, Weather, Operational)
        
        **Use Case:** Proactive exception management - identify delays before they impact operations.
        """)
        
        st.markdown("---")
        
        # Load logistics data
        logistics_data = load_logistics_data()
        
        if logistics_data and LOGISTICS_AVAILABLE:
            # Extract shipments from nested structure
            shipments = logistics_data.get('shipments', [])
            metadata = logistics_data.get('metadata', {})
            
            if shipments:
                # Summary metrics row
                col_m1, col_m2, col_m3, col_m4 = st.columns(4)
                
                with col_m1:
                    st.metric(
                        "Active Shipments", 
                        metadata.get('total_shipments', len(shipments)),
                        delta=None
                    )
                
                with col_m2:
                    delayed_count = metadata.get('status_breakdown', {}).get('delayed', 0)
                    st.metric(
                        "Delayed", 
                        delayed_count,
                        delta=f"{delayed_count} at risk",
                        delta_color="inverse" if delayed_count > 0 else "normal"
                    )
                
                with col_m3:
                    at_risk_value = metadata.get('at_risk_value_gbp', 0)
                    st.metric(
                        "At-Risk Cargo Value",
                        f"£{at_risk_value:,.0f}",
                        delta=f"{(at_risk_value / metadata.get('total_cargo_value_gbp', 1) * 100):.1f}% of total"
                    )
                
                with col_m4:
                    risk_dist = metadata.get('risk_distribution', {})
                    high_risk = risk_dist.get('Geopolitical', 0) + risk_dist.get('Weather', 0)
                    st.metric(
                        "High-Risk Routes",
                        high_risk,
                        delta="Geopolitical + Weather"
                    )
                
                st.markdown("---")
                
                # Convert to DataFrame for Plotly
                ship_df = pd.DataFrame(shipments)
                
                # 1. INTERACTIVE MAP VISUALIZATION
                st.subheader("🗺️ Live Shipment Tracking Map")
                
                # Create scatter geo map
                fig_map = px.scatter_geo(
                    ship_df,
                    lat='lat',
                    lon='lon',
                    color='status',
                    hover_name='id',
                    hover_data={
                        'origin': True,
                        'destination': True,
                        'mode': True,
                        'risk_detail': True,
                        'eta_days': True,
                        'lat': False,
                        'lon': False,
                        'status': False
                    },
                    color_discrete_map={
                        'Delayed': '#DC2626',  # Red
                        'On Time': '#10B981',  # Green
                        'Scheduled': '#3B82F6'  # Blue
                    },
                    size_max=20,
                    title="Global Shipment Positions - Real-Time GPS Telemetry"
                )
                
                # Configure map appearance
                fig_map.update_geos(
                    projection_type="natural earth",
                    showcoastlines=True,
                    coastlinecolor="Black",
                    showland=True,
                    landcolor="#F5F5F5",
                    showocean=True,
                    oceancolor="#E0F2FE",
                    showcountries=True,
                    countrycolor="Gray"
                )
                
                fig_map.update_layout(
                    height=550,
                    margin={"r": 0, "t": 40, "l": 0, "b": 0},
                    title={
                        'x': 0.5,
                        'xanchor': 'center',
                        'font': {'size': 16, 'color': '#1E3A8A'}
                    },
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=1.02,
                        xanchor="right",
                        x=1
                    )
                )
                
                st.plotly_chart(fig_map, use_container_width=True)
                
                st.markdown("---")
                
                # 2. RISK INTELLIGENCE PANELS
                col_risk1, col_risk2 = st.columns([1, 1])
                
                with col_risk1:
                    st.subheader("⚠️ Active Risk Alerts")
                    
                    # Filter for delayed shipments
                    delayed_shipments = ship_df[ship_df['status'] == 'Delayed']
                    
                    if not delayed_shipments.empty:
                        for idx, row in delayed_shipments.iterrows():
                            # Risk color coding
                            risk_emoji = "🔴" if row['risk_factor'] == 'High' else "🟡"
                            
                            with st.expander(f"{risk_emoji} {row['id']} - {row['risk_type']} Risk", expanded=True):
                                st.markdown(f"""
                                **Route:** {row['origin']} ➡️ {row['destination']}  
                                **Transport:** {row['mode_icon']} {row['mode']}  
                                **Location:** {row['current_location']}  
                                **GPS:** `{row['lat']:.4f}, {row['lon']:.4f}`
                                """)
                                
                                st.error(f"**Impact:** {row['risk_detail']}")
                                
                                st.markdown(f"""
                                **Delay:** +{row['delay_hours']} hours  
                                **New ETA:** {row['eta_days']} days  
                                **Cargo Value:** £{row['cargo_value_gbp']:,.0f}  
                                **Priority:** {row['priority']}
                                """)
                    else:
                        st.success("✅ **No Active Shipment Risks Detected**")
                        st.caption("All shipments are on schedule with no reported delays.")
                
                with col_risk2:
                    st.subheader("📡 External Intelligence Feed")
                    st.info("**Live Stream:** Integrating signals from Weather APIs, News Aggregators, and Port Systems")
                    
                    # Mock intelligence feed (in production, this would be real-time API data)
                    st.markdown("""
                    #### Recent Updates (Last 6 Hours)
                    
                    **14:30 UTC** 🪧 **[Reuters]**  
                    *Transport union strikes announced in Calais, France.*  
                    ⚠️ Border delays expected 48-72 hours. Affects: SHP-EU-101
                    
                    **12:05 UTC** ⛈️ **[NOAA Weather]**  
                    *Tropical Storm Ciarán intensifying in Pacific.*  
                    🌊 15-meter waves reported. Severity: HIGH. Affects: SHP-NA-201
                    
                    **11:30 UTC** ✈️ **[FlightRadar24]**  
                    *TK-1984 (Ankara→London) on optimal flight path.*  
                    ✅ Clear skies, ETA confirmed. Affects: SHP-EU-102
                    
                    **09:15 UTC** ⛽ **[Fuel Index]**  
                    *Bunker Adjustment Factor (BAF) increased 2.1%.*  
                    💰 Sea freight costs rising. Impact: Medium
                    
                    **08:00 UTC** 🛃 **[US Customs]**  
                    *Mexico border fast-track lanes operational.*  
                    ✅ All North American truck routes green. Affects: SHP-NA-202
                    
                    **06:45 UTC** 🏭 **[System Alert]**  
                    *Backup shipment SHP-EU-105 ready for dispatch.*  
                    📦 Contingency stock available if SHP-EU-101 delay exceeds 72h.
                    """)
                    
                    st.markdown("---")
                    st.caption("**Data Sources:** NOAA, Reuters, FlightRadar24, Marine Traffic, Customs APIs")
                
                st.markdown("---")
                
                # 3. DETAILED SHIPMENT TABLE
                st.subheader("📋 Shipment Details - Complete Manifest")
                
                # Create display dataframe
                display_df = ship_df[[
                    'id', 'origin_city', 'destination_city', 'mode', 
                    'status', 'eta_days', 'cargo_type', 'risk_type'
                ]].copy()
                
                display_df.columns = [
                    'Shipment ID', 'Origin', 'Destination', 'Transport',
                    'Status', 'ETA (Days)', 'Cargo', 'Risk'
                ]
                
                st.dataframe(
                    display_df,
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        "Status": st.column_config.TextColumn(
                            "Status",
                            help="Current shipment status",
                        ),
                        "ETA (Days)": st.column_config.NumberColumn(
                            "ETA (Days)",
                            help="Estimated time to arrival",
                            format="%d days"
                        )
                    }
                )
            else:
                st.warning("No shipment data available in logistics file.")
        else:
            st.error("""
            ❌ **Shipment Tracking Unavailable**
            
            Logistics data could not be loaded.
            
            **Troubleshooting:**
            1. Verify `src/data_generation/generate_logistics_data.py` exists
            2. Run: `python src/data_generation/generate_logistics_data.py`
            3. Check that `data/logistics_live.json` was created
            4. Restart the dashboard
            """)
            
            if st.button("🔄 Generate Logistics Data", use_container_width=True):
                if LOGISTICS_AVAILABLE:
                    with st.spinner("Generating shipment tracking data..."):
                        try:
                            generate_logistics_data()
                            st.success("✅ Logistics data generated! Refreshing dashboard...")
                            import time
                            time.sleep(2)
                            st.rerun()
                        except Exception as e:
                            st.error(f"Generation failed: {str(e)}")
                else:
                    st.error("Logistics generator not available. Check imports.")


if __name__ == "__main__":
    main()
