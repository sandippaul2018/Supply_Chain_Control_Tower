# Interactive Dashboard Testing Guide

## Quick Test Checklist

### ✅ Test 1: Human-in-the-Loop Approval (Tab 2)

**Steps:**
1. Open dashboard: http://localhost:8503
2. Navigate to **Tab 2: Control Tower**
3. Verify you see 4 analysis messages in chat format:
   - 🔍 Risk Detected
   - 📉 Impact Analysis
   - 🧠 Strategy
   - 📋 Proposal (ending with "⏸️ Awaiting Human Approval")

4. Look for approval buttons:
   ```
   ⚠️ Pending Human Authorization
   
   [✅ Authorize Switch] [❌ Reject Plan]
   ```

5. Click **"✅ Authorize Switch"**

6. Verify page refreshes and shows 6 execution messages:
   - ✅ Plan Authorized (human message)
   - 📞 Connecting to API
   - 💬 Negotiation
   - 🤝 Success: PO generated
   - 🚚 Logistics: Air freight booked
   - ✅ Order Confirmed

7. Verify final success message:
   ```
   ✅ PROCUREMENT COMPLETE
   Order placed with Turkey supplier
   ```

**Expected Behavior:**
- Analysis phase visible immediately
- Execution phase hidden until approval
- Smooth transition after button click
- Chat messages use appropriate avatars (🔍, 🤖, 👤, 💼)

---

### ✅ Test 2: Model Retraining (Tab 3)

**Steps:**
1. Navigate to **Tab 3: MLOps Monitor**

2. If drift is detected, verify you see:
   ```
   ⚠️ SIMPLE DRIFT DETECTED
   
   Current volume (3,100) deviates from mean (1,800)
   Drift factor: 1.73x (Threshold: 1.5x)
   
   [Progress Bar: 45%] Estimated Model Accuracy: 45% (Degraded)
   ```

3. Verify "Action Required" section appears:
   ```
   ⚠️ Action Required: Model requires retraining
   
   [♻️ Trigger Retraining Pipeline]
   ```

4. Click **"♻️ Trigger Retraining Pipeline"**

5. Verify spinner appears:
   ```
   🔄 Retraining model on new data... 
   Tuning hyperparameters... 
   Validating accuracy...
   ```

6. After 3 seconds, verify updated metrics:
   ```
   ✅ Model V1.1 (Retrained) - Healthy
   
   [Progress Bar: 96%] Model Accuracy: 96% (Optimal after retraining)
   
   Retraining Results:
   - New training data: Last 90 days (including crisis period)
   - Accuracy improvement: +51 percentage points
   - MAE reduced: 247.88 → 42.15 units/day
   - Model version: V1.0 → V1.1
   ```

7. Verify reset button appears:
   ```
   [🔄 Reset Model State (Test)]
   ```

**Expected Behavior:**
- Drift alert shows when volume > 1.5x average
- Retraining button triggers 3-second spinner
- Metrics update from 45% → 96% accuracy
- Reset button allows multiple tests

---

### ✅ Test 3: Simulation Lab State Reset (Tab 4)

**Steps:**
1. Navigate to **Tab 4: Simulation Lab**

2. Note current state:
   - Check Tab 2: Is approval granted? (is_approved = True/False)
   - Check Tab 3: Is model retrained? (is_model_retrained = True/False)

3. In Simulation Lab, configure new scenario:
   - Demand Spike: 1.5x (instead of 1.73x)
   - Supplier Status: Normal (instead of Force Majeure)

4. Click **"💥 Run Simulation"**

5. Verify success message shows:
   ```
   ✅ Simulation Complete!
   
   - Demand Multiplier: 1.5x (50.0% spike)
   - Supplier Status: Normal
   - Files Generated: 10
   
   Session State Reset:
   - Approval status: Reset to pending
   - Model retraining: Reset to initial state
   ```

6. After auto-refresh, navigate to Tab 2:
   - Verify approval button is back (not approved)
   - Verify agent messages reflect new scenario (if any)

7. Navigate to Tab 3:
   - Verify model retraining status is reset
   - Verify drift detection reflects new data

**Expected Behavior:**
- Simulation resets both session state variables
- New data files generated (10 files)
- Dashboard auto-refreshes after 2 seconds
- All tabs reflect new scenario

---

### ✅ Test 4: Chat Message Avatars

**Verify avatar mapping in Tab 2:**

| Role        | Avatar | Example Message                  |
|-------------|--------|----------------------------------|
| `assistant` | 🔍     | "Risk Detected"                  |
| `ai`        | 🤖     | "Strategy: Identified backup"    |
| `human`     | 👤     | "Plan Authorized"                |
| `assistant` | 💼     | "Success: PO generated"          |

**Expected Behavior:**
- Each message has appropriate icon
- Chat bubbles are properly formatted
- Emojis render correctly in content

---

### ✅ Test 5: Session State Persistence

**Steps:**
1. Go to Tab 2, approve the plan (is_approved = True)
2. Navigate to Tab 1 (Executive Briefing)
3. Navigate back to Tab 2
4. **Verify**: Execution steps are still visible (state persisted)

5. Go to Tab 3, trigger retraining (is_model_retrained = True)
6. Navigate to Tab 4 (Simulation Lab)
7. Navigate back to Tab 3
8. **Verify**: Retrained model status is still shown (state persisted)

**Expected Behavior:**
- Session state survives tab navigation
- No reset unless:
  - New simulation run
  - Browser refresh (F5)
  - New browser session

---

### ✅ Test 6: Edge Cases

#### Case 1: No Agent Log File

**Steps:**
1. Temporarily rename/delete `data/agent_audit_log.json`
2. Refresh dashboard
3. Go to Tab 2

**Expected:**
```
🤖 Agents analyzing situation...

Run: python src/agents/supply_chain_agents.py
```

#### Case 2: Normal Operations (No Crisis)

**Steps:**
1. Run simulation with:
   - Demand: 1.0x
   - Supplier: Normal
2. Go to Tab 2

**Expected:**
```
✅ Operations Normal

Agents standing by. No autonomous actions required.
```

#### Case 3: Legacy JSON Format

**Steps:**
1. Use old format JSON (with `interactions` instead of `analysis_steps`)
2. Refresh dashboard
3. Go to Tab 2

**Expected:**
```
💬 AI Agent Conversation (Legacy Format)

[Shows old-style messages]
```

---

## Success Criteria

✅ **Tab 2 (Control Tower)**
- Analysis phase displays immediately
- Approval button functional
- Execution phase appears after approval
- Chat avatars render correctly

✅ **Tab 3 (MLOps Monitor)**
- Drift detection works
- Retraining button triggers workflow
- Metrics update correctly (45% → 96%)
- Reset button functional

✅ **Tab 4 (Simulation Lab)**
- New scenarios generate data
- Session state resets properly
- Auto-refresh works (2 seconds)
- All tabs reflect new scenario

✅ **Session State**
- Persists across tab navigation
- Resets on new simulation
- Two variables: is_approved, is_model_retrained

✅ **Error Handling**
- Missing files handled gracefully
- Legacy format supported
- Empty log displays help message

---

## Common Issues & Solutions

### Issue: Approval button not appearing

**Cause**: `supplier_status.json` has `"current_status": "Normal"`

**Solution**: Run simulation with "Force Majeure" status:
```python
generate_supply_chain_data(demand_multiplier=1.73, supplier_status="Force Majeure")
```

### Issue: Execution steps not showing after approval

**Cause**: Session state not updated or page didn't rerun

**Solution**: 
- Check browser console for errors
- Verify `st.rerun()` is called after button click
- Try manual refresh (F5)

### Issue: Retraining button not appearing

**Cause**: No drift detected (volume < 1.5x average)

**Solution**: Run simulation with higher demand:
```python
generate_supply_chain_data(demand_multiplier=1.8, supplier_status="Normal")
```

### Issue: State not resetting on new simulation

**Cause**: State reset code not executing

**Solution**: 
- Verify submit button in Simulation Lab is clicked
- Check terminal for errors
- Verify files are regenerating

---

## Testing Workflow (Full Demo Run)

### Phase 1: Initial Crisis (5 minutes)

1. **Setup**: Run agents to generate crisis scenario
   ```powershell
   python src/agents/supply_chain_agents.py
   ```

2. **Tab 1**: Read Executive Briefing
   - Explain use case
   - Show ROI calculation (4,567%)

3. **Tab 2**: Control Tower workflow
   - Read 4 analysis messages
   - Discuss human decision point
   - Click "Authorize Switch"
   - Read 6 execution messages
   - Celebrate success

4. **Tab 3**: MLOps Monitor
   - Show drift detection (45% accuracy)
   - Click "Trigger Retraining"
   - Show improvement (96% accuracy)

### Phase 2: Alternative Scenario (3 minutes)

5. **Tab 4**: Simulation Lab
   - Change to: 2.0x demand, Normal supplier
   - Run simulation
   - Observe state reset

6. **Tab 2**: Verify new scenario
   - Different crisis level or no crisis
   - State reset: approval pending again

### Phase 3: Q&A (2 minutes)

7. Answer questions:
   - Technical architecture
   - Integration points
   - Production deployment
   - ROI methodology

---

**Total Demo Time**: 10 minutes
**Interactive Elements**: 2 button clicks + 1 simulation
**Storytelling**: Human-in-the-loop, MLOps automation, crisis simulation
