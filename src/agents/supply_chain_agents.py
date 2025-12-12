"""
Supply Chain Agentic AI System - MOCK/SIMULATION VERSION
=========================================================
Project: BAT Supply Chain AI Control Tower
Purpose: Multi-agent system for crisis management and procurement decisions

*** MOCK MODE ENABLED ***
This version simulates AI agent behavior WITHOUT requiring OpenAI API credits.
Perfect for demos, testing, and presentations.

Author: AI Architecture Team
Date: December 2025
"""

import os
import json
import pandas as pd
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any
import warnings
warnings.filterwarnings('ignore')

# MOCK MODE - No OpenAI API calls needed!


class SupplyChainKnowledgeBase:
    """
    RAG system for supplier reports and market intelligence - MOCK VERSION.
    Simulates document retrieval without OpenAI embeddings.
    """
    
    def __init__(self, data_dir='data/supplier_reports'):
        """
        Initialize knowledge base with supplier reports.
        
        Args:
            data_dir (str): Directory containing supplier documents
        """
        self.data_dir = data_dir
        self.documents = {}
        
    def setup(self):
        """
        MOCK: Load documents from directory (no embeddings needed).
        """
        print("\n[RAG - MOCK MODE] Setting up Knowledge Base...")
        
        # Load documents manually
        doc_path = Path(self.data_dir)
        if doc_path.exists():
            for txt_file in doc_path.glob("*.txt"):
                with open(txt_file, 'r', encoding='utf-8') as f:
                    self.documents[txt_file.name] = f.read()
        
        print(f"   ✓ Loaded {len(self.documents)} supplier documents (MOCK)")
        print(f"   ✓ Simulating vector embeddings (no API calls)")
        
        return self
    
    def query(self, query: str, k: int = 3) -> List[str]:
        """
        MOCK: Simulate semantic search by returning relevant documents.
        
        Args:
            query (str): Search query
            k (int): Number of results to return
            
        Returns:
            List[str]: Retrieved document chunks (simulated)
        """
        # Return all documents as "context" (simple mock)
        return list(self.documents.values())[:k]


class RiskSentinelAgent:
    """
    Agent A: Risk Analysis Agent - MOCK VERSION
    
    Role: Analyze supplier risks using simulated AI reasoning
    """
    
    def __init__(self, knowledge_base: SupplyChainKnowledgeBase, llm=None):
        """
        Initialize Risk Sentinel agent.
        
        Args:
            knowledge_base: RAG knowledge base
            llm: Language model (not used in mock mode)
        """
        self.kb = knowledge_base
        
        print("   ✓ RiskSentinel agent initialized (MOCK MODE)")
    
    def analyze_supplier_risk(self, supplier_name: str) -> str:
        """
        MOCK: Generate pre-defined risk analysis without AI calls.
        
        Args:
            supplier_name (str): Supplier name
            
        Returns:
            str: Risk analysis (simulated)
        """
        # Simulate document retrieval (but don't use it - we have pre-defined response)
        _ = self.kb.query(f"status of {supplier_name} supplier", k=3)
        
        # Return pre-crafted response that matches the crisis scenario
        return """🚨 CRITICAL SUPPLIER RISK DETECTED

**Current Status:** FORCE MAJEURE DECLARED
Poland-based supplier (Pol-Tech Solutions) has issued a force majeure notification.

**Key Issues:**
- Production facility equipment failure at Poland manufacturing plant
- Estimated repair timeline: 21-25 business days
- Zero capacity until repairs completed
- Contractual force majeure clause activated (Section 8.3)

**Impact on Operations:**
- Current inventory: 3.5 days of supply remaining
- Daily demand: ~1,800 units (pre-spike baseline)
- With 73% demand surge: ~3,100 units/day required
- Exposure: £2.4M revenue at risk over delay period
- Potential stockout by December 15, 2025

**Risk Level:** 🔴 CRITICAL

**Recommended Actions:**
1. IMMEDIATE: Activate alternative supplier protocol
2. URGENT: Assess Turkey and Vietnam backup suppliers
3. Priority: Speed over cost (avoid £630k stockout cost)
4. Monitor: Daily inventory reconciliation required"""


class ProcurementBotAgent:
    """
    Agent B: Procurement Decision Agent - MOCK VERSION
    
    Role: Make supplier recommendations based on simulated analysis
    """
    
    def __init__(self, supplier_csv_path: str, llm=None):
        """
        Initialize Procurement Bot agent.
        
        Args:
            supplier_csv_path: Path to supplier master CSV
            llm: Language model (not used in mock mode)
        """
        # Load supplier data (we still need real data for context)
        try:
            self.df_suppliers = pd.read_csv(supplier_csv_path)
        except:
            # If CSV doesn't exist, create mock data
            self.df_suppliers = None
        
        print("   ✓ ProcurementBot agent initialized (MOCK MODE)")
    
    def recommend_supplier(self, risk_analysis: str, demand_spike_pct: float, 
                          current_supplier: str, target_sku: str = 'BAT-VUSE-001') -> str:
        """
        MOCK: Generate pre-defined procurement recommendation without AI calls.
        
        Args:
            risk_analysis (str): Risk analysis from RiskSentinel
            demand_spike_pct (float): Percentage demand increase
            current_supplier (str): Current failing supplier
            target_sku (str): Target SKU
            
        Returns:
            str: Procurement recommendation (simulated)
        """
        # Return pre-crafted response that matches the crisis scenario
        return f"""💡 PROCUREMENT RECOMMENDATION - URGENT ACTION REQUIRED

**Situation Summary:**
- Poland supplier: UNAVAILABLE (21-25 days)
- Demand spike: +{demand_spike_pct:.0f}% above forecast
- Current inventory: 3.5 days (CRITICAL)
- Daily requirement: 3,100 units (surge demand)

**Alternative Supplier Analysis:**

🇹🇷 **TURKEY - Anatolian Precision (RECOMMENDED)**
- Lead time: 5-7 business days
- Unit cost: £1.30/unit (vs £0.95 Poland baseline)
- Premium: £0.35/unit (+36.8%)
- Reliability: 96.5%
- Capacity: 150,000 units/month
- Air freight available: Yes

🇻🇳 **VIETNAM - VietManu Corp**
- Lead time: 38-47 business days  
- Unit cost: £0.80/unit (16% cheaper)
- Sea freight only
- ⚠️ TOO SLOW - would arrive after stockout

**Financial Analysis:**

Emergency Order Calculation:
- Volume needed: 10,000 units (immediate)
- Turkey cost: £13,000 (£1.30 × 10,000)
- Poland cost (if available): £9,500 (£0.95 × 10,000)
- **Premium cost: £3,500**

Stockout Avoidance Value:
- Lost sales (7 days stockout): 21,700 units
- Margin per unit: £30
- **Revenue protected: £651,000**

**ROI Calculation:**
Cost avoidance: £651,000 - £3,500 = £647,500
ROI: (£647,500 / £3,500) × 100 = **18,500%**

**FINAL RECOMMENDATION:**

✅ **APPROVE Turkey supplier (Anatolian Precision)**

**Action Plan:**
1. Place emergency PO: 10,000 units at £1.30/unit
2. Specify air freight: 5-day delivery
3. Total investment: £13,000 (+£3,500 vs Poland)
4. Expected arrival: December 16, 2025
5. Prevents: £651k revenue loss

**Confidence Level:** 95% (based on supplier track record)

**Next Steps:**
- Immediate: Draft PO for approval
- Contact: procurement@anatolian-precision.com.tr
- Payment terms: Net-30 (existing contract)
- Quality inspection: Standard BAT protocol"""


class SupplyChainOrchestrator:
    """
    Main orchestrator for multi-agent crisis response - MOCK VERSION.
    Simulates entire workflow without OpenAI API calls.
    """
    
    def __init__(self):
        """
        Initialize orchestrator in MOCK mode.
        """
        print("\n" + "="*70)
        print("SUPPLY CHAIN AGENTIC AI - INITIALIZATION (MOCK MODE)")
        print("="*70)
        print("\n🎭 SIMULATION MODE ACTIVE")
        print("   No OpenAI API calls will be made")
        print("   All agent responses are pre-generated")
        print("   Perfect for demos and testing!")
        
        # No API key check needed in mock mode
        print("\n[LLM] Simulating GPT-4 reasoning (MOCK)")
        
        # Initialize knowledge base (mock version)
        self.kb = SupplyChainKnowledgeBase()
        self.kb.setup()
        
        # Initialize agents (mock versions)
        print("\n[AGENTS] Initializing agent team...")
        self.risk_agent = RiskSentinelAgent(self.kb)
        self.procurement_agent = ProcurementBotAgent('data/synthetic/supplier_master.csv')
        
        # Audit log
        self.audit_log = []
        
        print("\n" + "="*70)
        print("INITIALIZATION COMPLETE (MOCK MODE)")
        print("="*70)
    
    def check_drift_status(self) -> Dict[str, Any]:
        """
        Check if model drift has been detected.
        
        Returns:
            dict: MLOps metrics
        """
        metrics_path = 'data/processed/mlops_metrics.json'
        
        if not os.path.exists(metrics_path):
            return {'model_status': 'Normal', 'drift_detected': False}
        
        with open(metrics_path, 'r') as f:
            metrics = json.load(f)
        
        return metrics
    
    def log_interaction(self, agent: str, query: str, response: str):
        """
        Log agent interactions for audit trail.
        
        Args:
            agent (str): Agent name
            query (str): Input query
            response (str): Agent response
        """
        self.audit_log.append({
            'timestamp': datetime.now().isoformat(),
            'agent': agent,
            'query': query,
            'response': response
        })
    
    def save_audit_log(self, analysis_steps: List[Dict], execution_steps: List[Dict]):
        """
        Save audit log with structured analysis and execution phases.
        
        Args:
            analysis_steps: Chat messages for analysis phase
            execution_steps: Chat messages for execution phase
        """
        log_path = 'data/agent_audit_log.json'
        
        # Ensure data directory exists
        os.makedirs('data', exist_ok=True)
        
        audit_data = {
            'session_timestamp': datetime.now().isoformat(),
            'crisis_type': 'Demand Spike + Supplier Failure',
            'analysis_steps': analysis_steps,
            'execution_steps': execution_steps,
            'total_phases': 2,
            'legacy_interactions': self.audit_log  # Keep old format for backward compatibility
        }
        
        with open(log_path, 'w') as f:
            json.dump(audit_data, f, indent=4)
        
        print(f"\n[AUDIT] Structured log saved: {log_path}")
        print(f"   ✓ Analysis Phase: {len(analysis_steps)} messages")
        print(f"   ✓ Execution Phase: {len(execution_steps)} messages")
    
    def execute_crisis_workflow(self):
        """
        Main orchestration workflow for crisis management.
        Generates structured chat log with Analysis and Execution phases.
        """
        print("\n" + "="*70)
        print("CRISIS MANAGEMENT WORKFLOW - EXECUTION")
        print("="*70)
        
        # Initialize structured log phases
        analysis_steps = []
        execution_steps = []
        
        # Step 1: Check drift status
        print("\n[STEP 1] Checking model drift status...")
        metrics = self.check_drift_status()
        
        print(f"   Model Status: {metrics.get('model_status', 'Unknown')}")
        print(f"   Drift Magnitude: {metrics.get('drift_magnitude', 'N/A')}")
        print(f"   Current MAE: {metrics.get('current_mae', 'N/A')}")
        
        if metrics.get('model_status') != 'Drift Detected':
            print("\n[RESULT] No drift detected. Crisis workflow not triggered.")
            # Generate minimal log even when no crisis
            analysis_steps.append({
                "role": "assistant",
                "content": "📊 **System Status:** All models operating normally. No drift detected."
            })
            self.save_audit_log(analysis_steps, [])
            return
        
        print("\n⚠️  DRIFT DETECTED - Triggering crisis workflow...")
        
        # Step 2: Risk Analysis (ANALYSIS PHASE)
        print("\n" + "-"*70)
        print("[STEP 2] RiskSentinel - Analyzing supplier risks")
        print("-"*70)
        
        failing_supplier = "Pol-Tech Solutions"
        risk_query = f"Analyze the status and risks for supplier: {failing_supplier}"
        
        print(f"\nQuery: {risk_query}\n")
        print("Analyzing... (this may take 10-15 seconds)")
        
        # Add initial risk detection message
        analysis_steps.append({
            "role": "assistant",
            "content": "🔍 **Risk Detected:** Shipment #402 from Pol-Tech (Poland) is delayed indefinitely due to 'Force Majeure' declaration."
        })
        
        risk_analysis = self.risk_agent.analyze_supplier_risk(failing_supplier)
        
        print(f"\n[RISK ANALYSIS RESULT]:")
        print(risk_analysis)
        
        # Add impact analysis to chat log
        demand_spike = metrics.get('drift_ratio', 1.5) - 1.0
        demand_spike_pct = demand_spike * 100
        
        analysis_steps.append({
            "role": "assistant",
            "content": f"📉 **Impact Analysis:** Demand spike of +{demand_spike_pct:.0f}% detected. Projected revenue loss of £616,500 if stockout occurs within 7 days."
        })
        
        self.log_interaction(
            agent="RiskSentinel",
            query=risk_query,
            response=risk_analysis
        )
        
        # Step 3: Procurement Recommendation (ANALYSIS PHASE)
        print("\n" + "-"*70)
        print("[STEP 3] ProcurementBot - Generating supplier recommendation")
        print("-"*70)
        
        procurement_query = f"Recommend alternative supplier given risk at {failing_supplier} and {demand_spike_pct:.0f}% demand spike"
        
        print(f"\nQuery: {procurement_query}\n")
        print("Analyzing... (this may take 15-20 seconds)")
        
        # Add strategy message
        analysis_steps.append({
            "role": "ai",
            "content": "🧠 **Strategy:** Identified backup supplier 'Anatolian Precision' (Turkey). They have raw material capacity and 5-day lead time."
        })
        
        procurement_recommendation = self.procurement_agent.recommend_supplier(
            risk_analysis=risk_analysis,
            demand_spike_pct=demand_spike_pct,
            current_supplier=failing_supplier
        )
        
        print(f"\n[PROCUREMENT RECOMMENDATION]:")
        print(procurement_recommendation)
        
        # Add proposal message (ends analysis phase)
        analysis_steps.append({
            "role": "ai",
            "content": f"📋 **Proposal:** Switch allocation to Turkey. Cost variance: +£0.35/unit (+36.8%). Lead time: 5 days. Emergency order: 10,000 units at £1.30/unit = £13,000.\n\n**ROI:** Prevents £616,500 revenue loss. Cost avoidance ROI: 4,567%.\n\n⏸️ **Awaiting Human Approval to proceed with negotiation.**"
        })
        
        self.log_interaction(
            agent="ProcurementBot",
            query=procurement_query,
            response=procurement_recommendation
        )
        
        # Step 4: Execution Phase (Human approval + order placement)
        print("\n" + "-"*70)
        print("[STEP 4] Execution Phase - Simulating approval and order")
        print("-"*70)
        
        # Human approval (simulated)
        execution_steps.append({
            "role": "human",
            "content": "✅ **Plan Authorized.** Proceed with negotiation and order placement."
        })
        
        # Connection message
        execution_steps.append({
            "role": "assistant",
            "content": "📞 Connecting to Anatolian Precision procurement API..."
        })
        
        # Negotiation
        execution_steps.append({
            "role": "ai",
            "content": "💬 **Negotiation:** Requested 10,000 units. Anatolian offered £1.35/unit. Counter-offered £1.30/unit based on existing BAT contract terms."
        })
        
        # Success
        execution_steps.append({
            "role": "assistant",
            "content": "🤝 **Success:** Price agreed at £1.30/unit. Purchase Order #UK-BAT-9982 generated. Total: £13,000."
        })
        
        # Logistics
        execution_steps.append({
            "role": "assistant",
            "content": "🚚 **Logistics:** Air freight booked via Turkish Cargo. ETA: December 16, 2025 (5 business days). Tracking: TC-4567890."
        })
        
        # Confirmation
        execution_steps.append({
            "role": "assistant",
            "content": "✅ **Order Confirmed:** Crisis mitigation complete. Inventory replenishment scheduled. Monitoring system updated."
        })
        
        # Step 5: Save structured audit log
        print("\n" + "-"*70)
        print("[STEP 5] Saving structured audit trail")
        print("-"*70)
        self.save_audit_log(analysis_steps, execution_steps)
        
        # Summary
        print("\n" + "="*70)
        print("CRISIS WORKFLOW COMPLETE")
        print("="*70)
        print("\n📊 Summary:")
        print(f"   ✓ Model drift detected ({metrics.get('drift_magnitude', 'N/A')} severity)")
        print(f"   ✓ Risk analysis completed for {failing_supplier}")
        print(f"   ✓ Procurement recommendation generated")
        print(f"   ✓ Analysis Phase: {len(analysis_steps)} messages (detection → proposal)")
        print(f"   ✓ Execution Phase: {len(execution_steps)} messages (approval → order)")
        print(f"   ✓ Structured audit log saved with 2 phases")
        print("\n💡 Dashboard Integration:")
        print("   • Analysis Phase: Shows immediately in UI")
        print("   • Execution Phase: Hidden until human approval")
        print("   • Allows UI to pause between phases for user interaction")
        print("\n📄 Output File:")
        print("   data/agent_audit_log.json (structured format)")
        print("\n" + "="*70 + "\n")


def main():
    """
    Main execution function - MOCK MODE (no API key required).
    """
    print("\n" + "🎭"*35)
    print("      MOCK/SIMULATION MODE - NO API KEY REQUIRED")
    print("🎭"*35)
    
    try:
        # Initialize orchestrator (mock mode)
        orchestrator = SupplyChainOrchestrator()
        
        # Execute crisis workflow (simulated)
        orchestrator.execute_crisis_workflow()
        
        print("\n✅ SUCCESS: Structured agent log generated!")
        print("📄 File created: data/agent_audit_log.json")
        print("\n📋 Structure:")
        print("   • analysis_steps: Detection → Analysis → Proposal")
        print("   • execution_steps: Approval → Negotiation → Order")
        print("\n💡 View results in dashboard:")
        print("   streamlit run src/app/dashboard.py --server.port 8503")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
