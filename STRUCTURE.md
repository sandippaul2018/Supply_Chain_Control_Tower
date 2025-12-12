# Project Structure - Detailed

## Complete Directory Tree

```
Project_Intelligent_Demand_Forecasting/
│
├── data/                                    # All datasets (synthetic)
│   ├── raw/                                # Raw time-series demand data
│   │   ├── demand_history.csv              # 2 years daily demand (10 SKUs × 3 regions)
│   │   └── metadata.json                   # Data generation metadata
│   ├── processed/                          # Feature-engineered data for ML
│   │   ├── train.csv                       # Training set (80%)
│   │   ├── test.csv                        # Test set (20%)
│   │   └── features.json                   # Feature engineering config
│   ├── contracts/                          # Supplier contract documents for RAG
│   │   ├── supplier_a_contract.pdf         # Synthetic contract PDFs
│   │   ├── supplier_b_contract.pdf
│   │   └── contract_index.json             # Contract metadata
│   └── risk_reports/                       # Risk assessment documents
│       ├── geopolitical_risks.txt          # Regional risk assessments
│       ├── weather_forecasts.txt           # Weather impact analysis
│       └── logistics_status.txt            # Logistics disruption reports
│
├── models/                                  # Trained ML models & embeddings
│   ├── forecasting/                        # Time-series forecasting models
│   │   ├── prophet_SKU-001_Region-A.pkl    # Prophet model checkpoints
│   │   ├── lstm_model.h5                   # Alternative LSTM model
│   │   └── metadata_SKU-001_Region-A.json  # Training metadata
│   └── embeddings/                         # RAG vector embeddings
│       ├── faiss_index.bin                 # FAISS vector store
│       ├── document_metadata.json          # Document mapping
│       └── embeddings_config.json          # Embedding model config
│
├── src/                                     # Source code (main logic)
│   ├── __init__.py                         # Package initializer
│   │
│   ├── ml/                                 # ML training & inference pipeline
│   │   ├── __init__.py
│   │   ├── train.py                        # Main training script (Prophet/LSTM)
│   │   ├── predict.py                      # Inference script for new data
│   │   ├── drift_detector.py               # Data/model drift detection (KS test, PSI)
│   │   ├── preprocessor.py                 # Feature engineering & data cleaning
│   │   ├── evaluator.py                    # Model evaluation (MAPE, RMSE, MAE)
│   │   └── models/                         # Model architecture definitions
│   │       ├── prophet_model.py            # Prophet wrapper class
│   │       └── lstm_model.py               # LSTM architecture (TensorFlow/Keras)
│   │
│   ├── agents/                             # Multi-agent AI system (LangChain)
│   │   ├── __init__.py
│   │   ├── risk_agent.py                   # Risk assessment agent (geopolitical, weather, capacity)
│   │   ├── procurement_agent.py            # Procurement optimization agent (supplier selection, quantities)
│   │   ├── orchestrator.py                 # Agent coordination & workflow management
│   │   ├── tools/                          # Agent tools (functions agents can call)
│   │   │   ├── forecast_tool.py            # Query forecast data
│   │   │   ├── rag_tool.py                 # Search contracts via RAG
│   │   │   └── calculator_tool.py          # Cost/inventory calculations
│   │   └── prompts/                        # LLM prompt templates
│   │       ├── risk_prompts.py             # Risk assessment prompts
│   │       └── procurement_prompts.py      # Procurement decision prompts
│   │
│   ├── rag/                                # RAG system for contract/document analysis
│   │   ├── __init__.py
│   │   ├── indexer.py                      # Index documents into FAISS vector store
│   │   ├── retriever.py                    # Semantic search retrieval
│   │   ├── vector_store.py                 # FAISS vector database management
│   │   ├── embedder.py                     # Text embedding (sentence-transformers)
│   │   └── document_loader.py              # Load PDFs, TXT files
│   │
│   ├── data_gen/                           # Synthetic data generation
│   │   ├── __init__.py
│   │   ├── demand_generator.py             # Generate time-series demand data
│   │   ├── contract_generator.py           # Generate synthetic supplier contracts
│   │   └── risk_generator.py               # Generate risk assessment reports
│   │
│   └── app/                                # Streamlit web application
│       ├── __init__.py
│       ├── dashboard.py                    # Main entry point (Control Tower)
│       ├── pages/                          # Multi-page app structure
│       │   ├── forecast_view.py            # Forecast dashboard page
│       │   ├── agent_chat.py               # Agent interaction page
│       │   ├── risk_monitor.py             # Risk dashboard page
│       │   └── mlops_status.py             # MLOps monitoring page
│       └── components/                     # Reusable UI components
│           ├── metrics_card.py             # Metric display widget
│           ├── chart_builder.py            # Plotly chart helpers
│           └── sidebar.py                  # Sidebar navigation
│
├── notebooks/                               # Jupyter notebooks for exploration
│   ├── 01_data_exploration.ipynb           # EDA of demand data
│   ├── 02_model_development.ipynb          # Model experimentation (Prophet, LSTM)
│   ├── 03_agent_testing.ipynb              # Test multi-agent workflows
│   └── 04_rag_experimentation.ipynb        # RAG system testing
│
├── tests/                                   # Unit & integration tests
│   ├── __init__.py
│   ├── test_ml/                            # ML pipeline tests
│   │   ├── test_train.py                   # Training script tests
│   │   ├── test_predict.py                 # Inference tests
│   │   └── test_drift_detector.py          # Drift detection tests
│   ├── test_agents/                        # Agent system tests
│   │   ├── test_risk_agent.py              # Risk agent tests
│   │   └── test_orchestrator.py            # Orchestrator tests
│   └── test_rag/                           # RAG system tests
│       ├── test_retriever.py               # Retrieval tests
│       └── test_indexer.py                 # Indexing tests
│
├── .github/                                 # CI/CD workflows (GitHub Actions)
│   └── workflows/
│       ├── mlops.yml                       # Auto-retraining pipeline (on drift or schedule)
│       ├── tests.yml                       # Run unit tests on PR
│       └── deploy.yml                      # Deploy Streamlit app (optional)
│
├── .streamlit/                              # Streamlit configuration
│   └── config.toml                         # UI theme, server settings
│
├── logs/                                    # Application logs
│   ├── app.log                             # Streamlit app logs
│   ├── training.log                        # ML training logs
│   └── agents.log                          # Agent interaction logs
│
├── .gitignore                               # Git ignore patterns
├── .env.example                             # Environment variables template
├── requirements.txt                         # Python dependencies
├── setup.py                                 # Package installation config
├── README.md                                # Project documentation (architecture, setup)
└── STRUCTURE.md                             # This file (detailed structure guide)
```

## Key File Descriptions

### Data Files
- **`demand_history.csv`**: 730 days × 10 SKUs × 3 regions = 21,900 records with features (date, sku, region, demand, is_promo, day_of_week)
- **`supplier_contracts.pdf`**: Synthetic contracts with pricing, lead times, capacity constraints, force majeure clauses

### Model Files
- **`prophet_*.pkl`**: Trained Prophet models (one per SKU-region combination)
- **`faiss_index.bin`**: Vector embeddings of contract documents for RAG retrieval

### Code Modules
- **`train.py`**: Complete training pipeline (load data → preprocess → train → evaluate → save)
- **`risk_agent.py`**: LangChain agent with tools to assess supply chain risks using RAG
- **`dashboard.py`**: Multi-page Streamlit app with forecast view, agent chat, risk monitor, MLOps status

### Configuration
- **`.env`**: API keys (OpenAI, Anthropic), paths, logging config
- **`config.toml`**: Streamlit UI customization (theme colors, port)

## Data Flow

1. **Data Generation** → `demand_generator.py` creates `demand_history.csv`
2. **Training** → `train.py` reads CSV, trains Prophet, saves `prophet_*.pkl`
3. **Indexing** → `indexer.py` embeds contracts, saves `faiss_index.bin`
4. **Inference** → Dashboard loads models, makes predictions, displays forecasts
5. **Agent Query** → User asks question → RAG retrieves contracts → Agent generates answer
6. **Drift Detection** → `drift_detector.py` compares new data distribution → triggers retraining if drift

## Tech Stack Summary

| Component        | Technology                          | Purpose                                    |
|------------------|-------------------------------------|--------------------------------------------|
| Forecasting      | Prophet, LSTM (TensorFlow)          | Time-series demand prediction              |
| Agents           | LangChain, OpenAI GPT-4             | Multi-agent risk & procurement decisions   |
| RAG              | FAISS, Sentence-Transformers        | Contract retrieval & context for agents    |
| UI               | Streamlit, Plotly                   | Interactive Control Tower dashboard        |
| MLOps            | GitHub Actions, MLflow, Evidently   | Auto-retraining, monitoring, drift detect  |
| Storage          | CSV (data), Pickle (models), JSON   | Self-contained, no external DB required    |

## Next Steps for Development

1. ✅ **Generate Data**: Run `python src/data_gen/demand_generator.py`
2. ✅ **Train Model**: Run `python src/ml/train.py`
3. ✅ **Index Contracts**: Run `python src/rag/indexer.py`
4. ✅ **Launch Dashboard**: Run `streamlit run src/app/dashboard.py`
5. 🔄 **Add Agents**: Implement LangChain agents in `src/agents/`
6. 🔄 **Enable RAG**: Connect agents to FAISS retriever
7. 🔄 **Setup CI/CD**: Configure GitHub Actions for auto-retraining
