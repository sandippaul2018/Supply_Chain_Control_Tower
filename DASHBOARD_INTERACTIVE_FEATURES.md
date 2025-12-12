# Dashboard Update: Human-in-the-Loop Workflows

## Overview
Successfully updated `src/app/dashboard.py` with interactive human-in-the-loop workflows for both **Control Tower** (Tab 2) and **MLOps Monitor** (Tab 3).

## Key Changes Implemented

### 1. Session State Management

```python
# Added at initialization
if 'is_approved' not in st.session_state:
    st.session_state['is_approved'] = False
if 'is_model_retrained' not in st.session_state:
    st.session_state['is_model_retrained'] = False
```

**Purpose**: Maintain user decisions across page interactions (approval status, retraining status)

---

## Tab 2: Control Tower - Approval Workflow

### Phase 1: Analysis (Always Visible)

The dashboard now displays the structured `analysis_steps` from `data/agent_audit_log.json`:

1. **Risk Detection** - "🔍 Shipment #402 delayed - Force Majeure"
2. **Impact Analysis** - "📉 Demand spike +176%, £616,500 at risk"
3. **Strategy** - "🧠 Backup supplier identified: Turkey"
4. **Proposal** - "📋 Switch to Turkey, £13,000 order, ROI 4,567%"

### Decision Point: Human Authorization

```python
if not st.session_state['is_approved']:
    # Show approval buttons
    ✅ Authorize Switch  |  ❌ Reject Plan
```

**User Action Required**: Click "✅ Authorize Switch" to proceed

### Phase 2: Execution (After Approval)

Once approved (`is_approved = True`), the dashboard reveals `execution_steps`:

1. **Human Approval** - "✅ Plan Authorized"
2. **Connection** - "📞 Connecting to procurement API"
3. **Negotiation** - "💬 Counter-offered £1.30/unit"
4. **Success** - "🤝 PO #UK-BAT-9982 generated"
5. **Logistics** - "🚚 Air freight booked, ETA Dec 16"
6. **Confirmation** - "✅ Order confirmed, crisis resolved"

### Workflow Diagram

```
┌─────────────────────────────────────────────────────────┐
│ Control Tower Tab                                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ 1. Display Analysis Steps (4 messages)                 │
│    ↓                                                    │
│ 2. Show "Authorize Switch" button                      │
│    ↓                                                    │
│ 3. User clicks button                                  │
│    ↓                                                    │
│ 4. Set is_approved = True                              │
│    ↓                                                    │
│ 5. st.rerun() - Refresh page                           │
│    ↓                                                    │
│ 6. Display Execution Steps (6 messages)                │
│    ↓                                                    │
│ 7. Show "Procurement Complete" success message         │
└─────────────────────────────────────────────────────────┘
```

---

## Tab 3: MLOps Monitor - Retraining Workflow

### Drift Detection

When drift is detected (current volume > 1.5x average):

```
⚠️ SIMPLE DRIFT DETECTED

Current volume (3,100) deviates significantly from training mean (1,800).

Drift factor: 1.73x (Threshold: 1.5x)

[Progress Bar: 45%] Estimated Model Accuracy: 45% (Degraded)
```

### Action Required: Trigger Retraining

```python
if st.button("♻️ Trigger Retraining Pipeline"):
    with st.spinner("Retraining model... Tuning hyperparameters..."):
        time.sleep(3)  # Simulate training
        st.session_state['is_model_retrained'] = True
        st.rerun()
```

**User Action**: Click "♻️ Trigger Retraining Pipeline"

### After Retraining

Dashboard shows improved metrics:

```
✅ Model V1.1 (Retrained) - Healthy

[Progress Bar: 96%] Model Accuracy: 96% (Optimal after retraining)

Retraining Results:
- New training data: Last 90 days (including crisis period)
- Accuracy improvement: +51 percentage points
- MAE reduced: 247.88 → 42.15 units/day
- Model version: V1.0 → V1.1
```

### Workflow Diagram

```
┌─────────────────────────────────────────────────────────┐
│ MLOps Monitor Tab                                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ 1. Detect drift (volume > 1.5x avg)                    │
│    ↓                                                    │
│ 2. Show red alert + "Trigger Retraining" button        │
│    ↓                                                    │
│ 3. User clicks button                                  │
│    ↓                                                    │
│ 4. Show spinner (3 second simulation)                  │
│    ↓                                                    │
│ 5. Set is_model_retrained = True                       │
│    ↓                                                    │
│ 6. st.rerun() - Refresh page                           │
│    ↓                                                    │
│ 7. Display success: 96% accuracy, V1.1 model           │
└─────────────────────────────────────────────────────────┘
```

---

## Tab 4: Simulation Lab - State Reset

### Automatic State Reset

When user runs a new simulation:

```python
if submitted:
    # Reset session state
    st.session_state['is_approved'] = False
    st.session_state['is_model_retrained'] = False
    
    # Generate new scenario
    generate_supply_chain_data(...)
    st.rerun()
```

**Purpose**: Allow users to test multiple scenarios with fresh state

---

## Integration with Agent Script

### Data Flow

```
┌────────────────────────────────────────────────────────┐
│ src/agents/supply_chain_agents.py                     │
│ (Generates structured JSON)                           │
└────────────────┬───────────────────────────────────────┘
                 │
                 ↓
┌────────────────────────────────────────────────────────┐
│ data/agent_audit_log.json                             │
│ {                                                      │
│   "analysis_steps": [...],  ← Phase 1: Always visible │
│   "execution_steps": [...]  ← Phase 2: After approval │
│ }                                                      │
└────────────────┬───────────────────────────────────────┘
                 │
                 ↓
┌────────────────────────────────────────────────────────┐
│ src/app/dashboard.py                                   │
│ Tab 2: Control Tower                                   │
│ - Load analysis_steps                                  │
│ - Show approval button                                 │
│ - If approved, load execution_steps                    │
└────────────────────────────────────────────────────────┘
```

---

## User Testing Workflow

### Step 1: Generate Crisis Scenario

```powershell
python src/agents/supply_chain_agents.py
```

This creates `data/agent_audit_log.json` with structured phases.

### Step 2: Open Dashboard

```powershell
streamlit run src/app/dashboard.py --server.port 8503
```

Navigate to: http://localhost:8503

### Step 3: Test Control Tower Workflow

1. Go to **Tab 2: Control Tower**
2. Observe 4 analysis messages in chat format
3. Click **"✅ Authorize Switch"** button
4. Watch 6 execution messages appear
5. See "✅ Procurement Complete" confirmation

### Step 4: Test MLOps Retraining

1. Go to **Tab 3: MLOps Monitor**
2. See drift alert (45% accuracy)
3. Click **"♻️ Trigger Retraining Pipeline"**
4. Watch spinner (3 seconds)
5. Observe 96% accuracy after retraining

### Step 5: Test Simulation Lab

1. Go to **Tab 4: Simulation Lab**
2. Adjust sliders (try 1.5x demand, "Normal" supplier)
3. Click **"💥 Run Simulation"**
4. Observe state reset and new scenario generation
5. Return to Tab 2 to see updated crisis (or no crisis)

---

## Technical Details

### Chat Message Rendering

```python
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
```

### State Persistence

Session state persists across:
- Tab switches
- Button clicks
- Reruns

But resets on:
- New simulation
- Page refresh (browser F5)
- New browser session

### Conditional Logic

```python
# Phase 1: Always show analysis
if analysis_steps:
    display_analysis()

# Decision point
if not is_approved:
    show_approve_button()

# Phase 2: Only if approved
else:
    display_execution()
```

---

## Benefits

### 1. Human-in-the-Loop Control
- **Transparency**: Users see AI reasoning before action
- **Accountability**: Explicit approval required for procurement
- **Trust**: Human maintains decision authority

### 2. Interactive MLOps
- **Visibility**: Users see model degradation in real-time
- **Action**: One-click retraining simulation
- **Education**: Demonstrates MLOps pipeline value

### 3. Narrative Flow
- **Suspense**: "What will the agent recommend?"
- **Decision**: "Should I approve this?"
- **Resolution**: "Order placed successfully"

### 4. Demo-Friendly
- **Repeatable**: Reset state for multiple demos
- **Customizable**: Adjust scenarios with sliders
- **Visual**: Chat interface with emojis and avatars

---

## File Locations

- **Dashboard**: `src/app/dashboard.py`
- **Agent Log**: `data/agent_audit_log.json`
- **Agent Script**: `src/agents/supply_chain_agents.py`
- **Documentation**: `AGENT_LOG_STRUCTURE.md`

---

## Next Steps for Presentation

### Demo Script

**Minute 1-2**: Executive Briefing
- Explain use case: Vuse Alto crisis
- Show business impact: £616,500 ROI

**Minute 3-5**: Control Tower (Human-in-the-Loop)
- Read agent analysis (4 messages)
- **Pause**: "Should I approve this?"
- Click authorize button
- Watch execution unfold (6 messages)

**Minute 6-7**: MLOps Monitor
- Show drift detection (45% accuracy)
- Click retraining button
- Show improvement (96% accuracy)

**Minute 8-9**: Simulation Lab
- Adjust sliders (e.g., 2.0x demand spike)
- Run simulation
- Return to Control Tower to see new crisis

**Minute 10**: Q&A
- Technical architecture
- ROI calculation
- Integration with existing systems

---

**Status**: ✅ Complete
**Deployed**: Dashboard running on http://localhost:8503
**Features**: Human approval, model retraining, session state management
