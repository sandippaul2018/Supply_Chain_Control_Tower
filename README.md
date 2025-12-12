# 🌍 Intelligent Supply Chain Control Tower - Global Multi-Region Platform

![Status](https://img.shields.io/badge/Status-Production--Ready-brightgreen)
![Python](https://img.shields.io/badge/Python-3.10%2B-green)
![Tech](https://img.shields.io/badge/Stack-Streamlit%20|%20LangChain%20|%20Prophet-orange)
![AI](https://img.shields.io/badge/AI-GPT--4%20|%20RAG%20|%20Multi--Agent-purple)
![Deployment](https://img.shields.io/badge/Platform-Multi--Region%20|%20Real--Time-blue)

## **Executive Summary**

This project demonstrates an **Autonomous, Self-Correcting Global Supply Chain Platform** designed for high-velocity consumer goods across multiple regions (Europe, North America, Asia-Pacific).

Unlike traditional dashboards that only *report* past disruptions, this system uses **Agentic AI**, **Predictive MLOps**, and **Real-Time Logistics Tracking** to:

1. **Predict** demand anomalies before they affect inventory (using Prophet forecasting)
2. **Detect** supply risks by reading unstructured supplier contracts (using RAG + FAISS)
3. **Track** shipments in real-time with GPS coordinates and external risk signals (Weather, Geopolitical)
4. **Resolve** shortages autonomously by negotiating with alternative suppliers (using Multi-Agent Orchestration)
5. **Simulate** crisis scenarios to test system resilience (Interactive Simulation Lab)

### **Business Impact**
- **£616,500 cost avoidance** via intelligent procurement switching
- **4,567% ROI** on emergency supplier premium
- **3.0x drift detection** preventing stockout crisis
- **Real-time shipment visibility** across 5 active logistics routes (3 transport modes)
- **£1.71M cargo at risk** monitored with geopolitical & weather intelligence
- **Autonomous decision-making** reducing response time from days to minutes

---

## **The Business Scenario (Demo Context)**

**Product:** *Vuse Alto - Menthol Pods* (High Margin SKU)

**The Crisis:**
- **73% demand spike** in UK market (21,900 units vs normal 12,600)
- **Force Majeure** declaration from primary supplier in Poland (21-25 day delay)
- **3.5 days inventory** remaining (critical stockout risk)
- **£630,000 potential revenue loss** if no action taken

**The Resolution:**
The system autonomously:
1. Detected **CRITICAL drift** (3.0x MAE degradation)
2. Analyzed supplier contracts via RAG (identified Poland force majeure clause)
3. Evaluated alternative suppliers (Turkey vs Vietnam cost/lead-time)
4. Recommended Turkey supplier switch (£1.30/unit, 5-7 days delivery)
5. **Protected £450k revenue** with £13,500 premium investment

---

## **System Architecture**

The solution is built on **five integrated layers** with global multi-region support:

### **1. Data Layer (Digital Twin Ecosystem)**
Generates realistic enterprise-scale supply chain data across regions:
- **Global Sales Data:** Multi-region CSV with Europe, North America, APAC
- **21,900+ records** of sales history (2 years + crisis spike patterns)
- **5 SKUs** across Vuse product portfolio (Alto, Vibe, Ciro, ePen, ePod)
- **4 suppliers** with varying statuses (Force Majeure, Active, Quote, Backup)
- **5 active shipments** with real GPS coordinates (🚛 Truck, ✈️ Air, 🚢 Sea)
- **Unstructured documents** (force majeure letters, procurement quotes, market intelligence)
- **Real-time logistics data** with risk signals (Weather, Geopolitical, None)

### **2. Predictive Layer (The "Watchtower")**
- **Model:** Facebook Prophet (time-series forecasting with changepoint detection)
- **Training:** Historical MAE: 98.05 units/day
- **Drift Detection:** Current MAE: 293.75 units/day (**3.0x degradation**)
- **Alert Trigger:** Automated CRITICAL status when drift > 1.5x threshold
- **Output:** 30-day forecast with confidence intervals
- **Visualization:** Dual-trace chart (Forecast vs Actuals) with red drift zone highlighting
- **Interactive Controls:** Range slider for timeline navigation, smart zoom to last 90 days

### **3. Logistics Intelligence Layer (The "Digital Twin")**
Real-time shipment tracking and risk monitoring:

**GPS Tracking:**
- 5 active shipments across 3 continents
- Real-time coordinates (lat/lon) for sea, air, truck transport
- Status monitoring: Delayed, On Time, Scheduled

**Risk Intelligence:**
- **Weather API Integration:** Storm tracking (e.g., Storm Ciarán impact on SHP-NA-201)
- **Geopolitical Monitoring:** French farmer protests delaying SHP-EU-101
- **ETA Prediction:** Dynamic delivery estimates based on transport mode

**Cargo Monitoring:**
- **Total Value:** £2,256,000 in transit
- **At-Risk Value:** £1,710,000 (75.8%) - delayed shipments
- **Units Tracking:** 75,200 units across 5 routes

### **4. Agentic Layer (The "Brain")**
Multi-agent system powered by LangChain + GPT-4:

**RiskSentinel Agent:**
- Uses RAG (FAISS vector store) to query supplier contract database
- Monitors for force majeure clauses, delivery delays, quality issues
- Calculates exposure (inventory days × daily demand × unit cost)
- Cross-references logistics delays with supplier performance

**ProcurementBot:**
- Analyzes alternative suppliers (cost, lead-time, capacity)
- Performs margin impact analysis (premium cost vs stockout cost)
- Generates actionable recommendations with confidence scores
- Negotiates terms with backup suppliers (Turkey, Vietnam)

**Knowledge Base:**
- 3 supplier documents ingested
- 7 text chunks in FAISS vector store
- OpenAI embeddings for semantic search
- Real-time policy updates from data generator

### **5. Presentation Layer (The "Control Tower")**
Streamlit dashboard with **5 integrated tabs** and global region switching:

**Tab 1: 📑 Executive Briefing**
- Project context and business scenario
- Technical architecture deep dive
- System components file mapping
- Real-world data integration strategy
- Production deployment roadmap

**Tab 2: 🗼 Control Tower**
- Real-time KPIs (inventory days, risk score, revenue exposure)
- **Sophisticated forecast chart** with dual traces (Forecast vs Actuals)
- Red drift zone annotation for crisis periods
- Range slider for interactive timeline navigation
- Crisis alert banner with agent recommendations
- Human-in-the-loop approval workflow

**Tab 3: 🧠 MLOps Monitor**
- Model performance metrics (MAE, drift ratio, accuracy)
- Drift detection visualization
- System health indicators
- Retraining workflow simulation
- Architecture diagram

**Tab 4: 🧪 Simulation Lab**
- **Crisis scenario generator** with configurable parameters
- Demand spike simulation (multiplier controls)
- Supplier status toggle (Force Majeure, Active)
- Multi-region simulation support
- Single-region focused testing
- System reset capability

**Tab 5: 🚚 Shipment Tracking (NEW)**
- **Interactive GPS map** (Plotly scatter_geo with natural earth projection)
- Color-coded shipments by status (Delayed: red, On Time: green, Scheduled: blue)
- **Summary metrics:** Active shipments, delayed count, at-risk value, high-risk routes
- **Risk alerts panel:** Expandable cards for delayed shipments with details
- **Intelligence feed:** Mock real-time updates (Reuters, NOAA, FlightRadar24)
- **Shipment manifest table:** Complete cargo tracking (8 columns)

---

## **Project Structure**

```text
Project_Intelligent_Demand_Forecasting/
├── data/
│   ├── global_sales_current.csv      # Multi-region sales data (Europe, NA, APAC)
│   ├── global_supplier_status.json   # Regional supplier mapping
│   ├── logistics_live.json           # 5 active shipments with GPS coordinates
│   ├── mlops_metrics.json            # Model performance tracking
│   ├── agent_audit_log.json          # Agent conversation history
│   ├── synthetic/                    # Generated datasets (10 files)
│   │   ├── crisis_scenario_sales.csv # Crisis-adjusted sales history
│   │   ├── supplier_master.csv       # 4 suppliers (Poland, Turkey, Vietnam, Mexico)
│   │   ├── inventory_snapshot.csv
│   │   ├── market_news_feed.json
│   │   ├── crisis_risk_assessment.json
│   │   ├── logistics_snapshot.json
│   │   ├── europe_demand_forecast.csv
│   │   ├── north_america_demand_forecast.csv
│   │   ├── apac_demand_forecast.csv
│   │   └── procurement_alternatives.csv
│   ├── supplier_reports/             # Unstructured documents for RAG
│   │   ├── poland_force_majeure.txt
│   │   ├── turkey_supplier_offer.txt
│   │   └── vietnam_quote.txt
│   ├── processed/                    # ML outputs
│   │   ├── forecast_results.csv
│   │   └── drift_analysis.json
│   └── visualizations/
│       └── forecast_plot.png
├── models/
│   └── forecasting/
│       └── prophet_vuse_model.pkl    # Trained Prophet model
├── src/
│   ├── agents/
│   │   └── supply_chain_agents.py    # LangChain multi-agent system
│   ├── app/
│   │   └── dashboard.py              # Streamlit Control Tower (1,595 lines)
│   ├── data_generation/
│   │   ├── generate_synthetic_data.py    # Crisis scenario generator
│   │   └── generate_logistics_data.py    # GPS shipment simulator (252 lines)
│   └── ml/
│       └── train_forecast_model.py   # Prophet training + drift detection
├── venv/                             # Python virtual environment
├── .env                              # OpenAI API key configuration
├── requirements.txt                  # Python dependencies
├── setup.ps1                         # Automated setup script
├── README.md                         # This file
└── HIGH_LEVEL_DESIGN.md              # Detailed technical architecture
```

---

## **Technology Stack**

### **Machine Learning**
- **Prophet**: Time-series forecasting with automatic changepoint detection
- **Scikit-learn**: MAE calculation and model evaluation
- **Pandas/NumPy**: Data manipulation and numerical operations

### **AI Agents**
- **LangChain**: Agent orchestration framework
- **OpenAI GPT-4**: Large language model for reasoning
- **FAISS**: Vector database for RAG (Facebook AI Similarity Search)
- **LangChain-OpenAI**: Chat models and embeddings
- **LangChain-Community**: Vector store integrations

### **Dashboard**
- **Streamlit**: Interactive web application framework
- **Plotly**: Interactive data visualizations
- **Python-dotenv**: Environment variable management

### **Dependencies**
```text
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
prophet>=1.1.4
langchain>=0.1.0
langchain-openai>=0.0.2
langchain-community>=0.0.13
openai>=1.6.0
faiss-cpu>=1.7.4
tiktoken>=0.5.2
plotly>=5.18.0
python-dotenv>=1.0.0
```

---

## **Quick Start Guide**

### **Prerequisites**
- Python 3.10 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- Windows PowerShell (for setup script)

### **Installation**

1. **Clone or download the project:**
   ```powershell
   cd 'C:\Users\sandip.paul\OneDrive - CEPTES SOFTWARE PRIVATE LIMITED\Personal\AI_learning\Project_Intelligent_Demand_Forecasting'
   ```

2. **Run automated setup:**
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force
   .\setup.ps1
   ```

   The setup script will:
   - Create Python virtual environment
   - Install all dependencies
   - Create directory structure
   - Generate `.env` file template

3. **Configure OpenAI API key:**
   Edit `.env` file and add your key:
   ```text
   OPENAI_API_KEY=sk-proj-your-key-here
   ```

### **Generate Crisis Scenario Data**

```powershell
& venv\Scripts\python.exe src\data_generation\generate_synthetic_data.py
```

**Output:**
- 8 data files created (~50KB total)
- Crisis scenario: 73% demand spike + supplier force majeure
- Inventory snapshot: 3.5 days remaining
- Risk assessment: 8.7/10 severity

### **Train Forecasting Model**

```powershell
& venv\Scripts\python.exe src\ml\train_forecast_model.py
```

**Output:**
- Prophet model trained on 3,655 historical records
- Drift detection: **3.0x MAE increase (CRITICAL)**
- 30-day forecast generated
- Model saved to `models/forecasting/prophet_vuse_model.pkl`

### **Run AI Agents (Optional)**

```powershell
& venv\Scripts\python.exe src\agents\supply_chain_agents.py
```

**Requirements:**
- OpenAI API key with available credits
- FAISS vector store setup (automatic)

**Note:** If OpenAI quota is exceeded, the system uses pre-generated `agent_audit_log.json` for demo purposes.

### **Generate Logistics Tracking Data**

```powershell
& venv\Scripts\python.exe src\data_generation\generate_logistics_data.py
```

**Output:**
- 5 shipments created with GPS coordinates
- Transport modes: 🚛 Truck (3), ✈️ Air (1), 🚢 Sea (1)
- Risk assessment: Geopolitical, Weather, None
- Total cargo value: £2,256,000
- At-risk value: £1,710,000 (delayed shipments)

### **Launch Control Tower Dashboard**

```powershell
& venv\Scripts\streamlit.exe run src\app\dashboard.py --server.port 8503
```

**Access:** Open browser to `http://localhost:8503`

**Features:**
- **Tab 1:** Executive briefing with technical architecture
- **Tab 2:** Control Tower with sophisticated forecast chart (dual traces, drift zone, range slider)
- **Tab 3:** MLOps monitoring with drift detection visualization
- **Tab 4:** Interactive simulation lab (demand spike, supplier status toggles)
- **Tab 5:** Real-time shipment tracking with GPS map and risk intelligence

---

## **Key Results & Metrics**

### **ML Performance**
| Metric | Historical | Current | Status |
|--------|-----------|---------|--------|
| MAE | 98.05 units/day | 293.75 units/day | 🔴 CRITICAL |
| Drift Ratio | 1.0x (baseline) | 3.0x | 🔴 +199.6% |
| Forecast Horizon | 30 days | 30 days | ✅ Active |

### **Business Impact**
| Metric | Value | Calculation |
|--------|-------|-------------|
| Revenue at Risk | £630,000 | 21,000 units × £30 margin |
| Emergency Premium | £13,500 | 10,000 units × £1.35 premium |
| Cost Avoidance | £616,500 | Revenue protected - Premium |
| ROI | 4,567% | £616.5k / £13.5k × 100 |

### **Agent Performance**
| Capability | Status | Details |
|-----------|--------|---------|
| RAG Retrieval | ✅ Operational | 3 docs, 7 chunks, semantic search |
| Risk Analysis | ✅ Operational | Poland force majeure detected |
| Procurement Logic | ✅ Operational | Turkey supplier recommended |
| Conversation Audit | ✅ Operational | 4 interactions logged |

---

## **Demo Narrative (Presentation Guide)**

### **Act 1: The Crisis Emerges**
*"Our Vuse Alto Menthol pods experienced a sudden 73% demand spike—far exceeding the Prophet model's forecast range. Simultaneously, our primary Polish supplier declared force majeure due to factory equipment failure."*

**Dashboard View:** Tab 1 (Executive View)
- Point to red "CRITICAL DRIFT" alert
- Highlight 3.5 days inventory remaining
- Show £630k revenue exposure

### **Act 2: The AI Brain Awakens**
*"Rather than waiting for human escalation, our RiskSentinel agent immediately queried the supplier contract database using RAG. It identified the force majeure clause and calculated our exposure at £2.4 million over the 21-day delay period."*

**Dashboard View:** Tab 2 (Agent War Room)
- Show RiskSentinel's first analysis message
- Display Poland force majeure letter
- Highlight exposure calculation

### **Act 3: The Autonomous Resolution**
*"The ProcurementBot then evaluated all alternative suppliers. Turkey offered 5-7 day delivery at £1.30/unit—a £13,500 premium. But compared to the £630k stockout cost, this represented a 4,567% ROI. The system autonomously recommended approval."*

**Dashboard View:** Tab 2 (Agent War Room)
- Show agent conversation flow
- Display Turkey vs Vietnam comparison
- Highlight final recommendation with ROI

### **Act 4: The MLOps Foundation**
*"This entire response was possible because our drift detection system flagged the 3.0x MAE degradation the moment it occurred—giving the agents a 14-day head start before stockout."*

**Dashboard View:** Tab 3 (MLOps)
- Show drift ratio chart
- Explain threshold logic (1.5x trigger)
- Display system architecture diagram

---

## **Technical Deep Dive**

### **Drift Detection Algorithm**
```python
# Calculate drift ratio
historical_mae = 98.05  # Baseline from training
current_mae = model.evaluate(recent_data)  # 293.75
drift_ratio = current_mae / historical_mae  # 3.0x

# Trigger alert if drift > threshold
DRIFT_THRESHOLD = 1.5
if drift_ratio > DRIFT_THRESHOLD:
    status = "CRITICAL"
    alert_stakeholders()
```

### **RAG Pipeline**
```python
# 1. Load supplier documents
docs = load_documents("data/supplier_reports/")

# 2. Split into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=1000)
chunks = splitter.split_documents(docs)  # 7 chunks

# 3. Create FAISS vector store
embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(chunks, embeddings)

# 4. Semantic search
results = vectorstore.similarity_search(
    "force majeure delay Poland supplier",
    k=3
)
```

### **Agent Decision Logic**
```python
# ProcurementBot recommendation algorithm
for supplier in alternative_suppliers:
    premium_cost = (supplier.price - baseline_price) * order_quantity
    stockout_cost = days_delay * daily_demand * unit_margin
    roi = (stockout_cost - premium_cost) / premium_cost
    
    if roi > 10.0 and supplier.lead_time < critical_date:
        recommend_approval(supplier, roi)
```

---

## **Troubleshooting**

### **Issue: "OPENAI_API_KEY not found"**
**Solution:**
1. Ensure `.env` file exists in project root
2. Verify API key format: `OPENAI_API_KEY=sk-proj-...`
3. Restart Python session to reload environment variables

### **Issue: "Error 429 - Quota exceeded"**
**Solution:**
- Visit [OpenAI Billing](https://platform.openai.com/account/billing)
- Add payment method or check usage limits
- **Alternative:** Use pre-generated `agent_audit_log.json` (no API calls needed)

### **Issue: "Port 8503 already in use"**
**Solution:**
```powershell
# Find and stop existing Streamlit process
Get-Process | Where-Object {$_.ProcessName -like "*streamlit*"} | Stop-Process -Force
```

### **Issue: LangChain import errors**
**Solution:**
```powershell
& venv\Scripts\pip.exe install --upgrade langchain langchain-openai langchain-community
```

---

## **Future Enhancements**

### **Phase 2 Roadmap**
- [ ] **Email/Slack Alerts:** Integrate notifications for drift detection
- [ ] **Multi-Region Support:** Expand to APAC and LATAM supplier networks
- [ ] **Historical Replay:** Visualize past crisis scenarios and agent decisions
- [ ] **A/B Testing:** Compare agent recommendations vs human decisions
- [ ] **Cost Optimization Agent:** Automatically negotiate prices with suppliers

### **Phase 3 Roadmap**
- [ ] **Real-Time Data Integration:** Connect to SAP/Oracle ERP systems
- [ ] **Blockchain Audit Trail:** Immutable log of agent decisions
- [ ] **Explainable AI Dashboard:** Visualize agent reasoning paths
- [ ] **Multi-Model Ensemble:** Combine Prophet with LSTM/Transformer forecasts
- [ ] **Cloud Deployment:** AWS/Azure hosting with auto-scaling

---

## **License & Credits**

**Project:** Intelligent Supply Chain Control Tower  
**Version:** 1.0.0 (Production-Ready Prototype)  
**Created:** December 2025  
**Author:** Supply Chain Innovation Lab  

**Technology Partners:**
- OpenAI (GPT-4, Embeddings)
- Facebook Research (Prophet, FAISS)
- LangChain (Agent Framework)
- Streamlit (Dashboard Platform)

**Disclaimer:** This is a demonstration system using synthetic data. Real-world deployment requires integration with enterprise ERP systems and regulatory compliance review.

---

## **Contact & Support**

For questions, demo requests, or implementation discussions:
- **Technical Issues:** Review troubleshooting section above
- **Business Inquiries:** Contact your supply chain innovation team
- **API Support:** [OpenAI Support](https://help.openai.com)

**Status Dashboard:** http://localhost:8503 (when running locally)
