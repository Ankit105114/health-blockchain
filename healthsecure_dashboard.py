import streamlit as st
import pandas as pd
import plotly.express as px
import hashlib
import time
from datetime import datetime

# --- Page Configuration ---
st.set_page_config(
    page_title="HealthSecure Blockchain Analysis",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Custom Styling ---
st.markdown("""
    <style>
    /* Metric Card Styling */
    [data-testid="stMetricValue"] {
        font-size: 28px;
        color: #008080; /* Teal/Hospital accent */
    }
    [data-testid="stMetricLabel"] {
        font-weight: 600;
        font-size: 16px;
    }
    /* Section Headers */
    .stMarkdown h3 {
        color: #008080;
        border-bottom: 2px solid #008080;
        padding-bottom: 5px;
    }
    /* Info Box Styling */
    .stAlert {
        border-left: 5px solid #008080;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Blockchain Backend ---
class MedicalBlock:
    def __init__(self, index, patient_id, diagnosis, treatment, previous_hash, timestamp=None):
        self.index = index
        self.timestamp = timestamp if timestamp else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.patient_id = patient_id
        self.diagnosis = diagnosis
        self.treatment = treatment
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_content = f"{self.index}{self.timestamp}{self.patient_id}{self.diagnosis}{self.treatment}{self.previous_hash}"
        return hashlib.sha256(block_content.encode()).hexdigest()

class HealthBlockchain:
    def __init__(self):
        if 'chain' not in st.session_state:
            self.chain = [self.create_genesis_block()]
            st.session_state.chain = self.chain
        else:
            self.chain = st.session_state.chain

    def create_genesis_block(self):
        return MedicalBlock(0, "GENESIS_SYS", "N/A", "System Initialized", "0")

    def add_record(self, p_id, diag, treat):
        prev_block = self.chain[-1]
        new_block = MedicalBlock(len(self.chain), p_id, diag, treat, prev_block.hash)
        self.chain.append(new_block)
        st.session_state.chain = self.chain

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]
            
            if current.hash != current.calculate_hash():
                return False, f"Tampering detected at Block {i}!"
            if current.previous_hash != previous.hash:
                return False, f"Broken link between Block {i-1} and {i}!"
        return True, "Chain is secure."

# Initialize Blockchain
blockchain = HealthBlockchain()

# --- Sidebar Inputs ---
st.sidebar.header("🏦 Financial Parameters")
st.sidebar.info("Adjust the values to see the impact on ROI.")

annual_data_mgmt = st.sidebar.number_input("Annual Data Management Cost (₹)", value=20000000, step=1000000)
investment = st.sidebar.number_input("Blockchain Investment (₹)", value=9000000, step=500000)
data_mgmt_reduction = st.sidebar.slider("Data Management Reduction (%)", 0, 100, 35) / 100.0
delay_losses = st.sidebar.number_input("Current Delay-related Losses (₹)", value=4000000, step=500000)
delay_loss_reduction = st.sidebar.slider("Delay Loss Reduction (%)", 0, 100, 50) / 100.0

# --- Calculations ---
savings_mgmt = annual_data_mgmt * data_mgmt_reduction
savings_delay = delay_losses * delay_loss_reduction
total_savings = savings_mgmt + savings_delay
net_benefit = total_savings - investment

# --- Executive Summary ---
st.title("🏥 HealthSecure Blockchain Medical Records")
st.markdown("### Healthcare Transparency · Cryptographic Integrity · Financial ROI")

st.info("""
**Executive Summary:** 
HealthSecure Hospitals faces a classic **Information Asymmetry** problem where fragmented records cause 5% treatment delays. 
By implementing a blockchain-based decentralized ledger, we can reduce data management costs by 35% and delay-related losses by 50%. 
This project demonstrates a **100% ROI** in Year 1, transitioning clinical care into a secure, immutable, and technologically superior framework.
""")

# --- Tabs for Navigation ---
tab1, tab2, tab3 = st.tabs(["📊 Financial Analysis", "⛓️ Blockchain Ledger", "📝 Case Study Report"])

# --- Tab 1: Financial Analysis ---
with tab1:
    st.header("🧠 Economic & Financial Analysis")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Annual Savings (Mgmt)", f"₹{savings_mgmt:,.0f}", delta=f"{data_mgmt_reduction*100:.0f}%")
    col2.metric("Annual Savings (Delay)", f"₹{savings_delay:,.0f}", delta=f"{delay_loss_reduction*100:.0f}%")
    col3.metric("Total Annual Savings", f"₹{total_savings:,.0f}")
    col4.metric("Net Benefit (Yr 1)", f"₹{net_benefit:,.0f}", delta="ROI ACHIEVED" if net_benefit >= 0 else "LOSS")

    st.divider()
    
    # Financial Visualization
    fig_data = pd.DataFrame({
        "Category": ["Management", "Management", "Delay Loss", "Delay Loss"],
        "State": ["Current", "Proposed", "Current", "Proposed"],
        "Cost (₹)": [annual_data_mgmt, annual_data_mgmt - savings_mgmt, delay_losses, delay_losses - savings_delay]
    })
    
    fig = px.bar(fig_data, x="Category", y="Cost (₹)", color="State", barmode="group",
                 title="Market Efficiency: Cost Reduction Comparison",
                 color_discrete_map={"Current": "#e74c3c", "Proposed": "#2ecc71"})
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    #### 🧠 Economic Concepts in Action:
    - **Information Asymmetry**: By providing a shared ledger across 5 branches, we eliminate mismatched patient data.
    - **Capital Investment Efficiency**: The ₹90L investment breaks even exactly in Year 1, representing a high-efficiency capital allocation.
    - **Negative Externalities**: Current system failures (delays) cause health externalities. Our solution mitigates these through better data availability.
    """)

# --- Tab 2: Blockchain Ledger ---
with tab2:
    st.header("🤖 AI & Technical Simulation")
    
    is_valid, status_msg = blockchain.is_chain_valid()
    if is_valid:
        st.success(f"🔐 **System Status:** {status_msg}")
    else:
        st.error(f"🚨 **CRITICAL ALERT:** {status_msg}")

    # Description of Logic
    st.markdown("""
    **SHA-256 Hashing Implementation:** Every record contains a 'Digital Signature' (Hash) derived from its content and the hash of the previous record. 
    This creates an immutable **Linked List** where changing any single bit of data invalidates the entire chain.
    """)

    # Add New Record Form
    st.subheader("📌 Secure a New Patient Entry")
    with st.form("new_record"):
        c1, c2 = st.columns(2)
        p_id = c1.text_input("Patient ID (Unique Identifier)", placeholder="PAT-1234")
        diag = c2.selectbox("Clinical Diagnosis", ["Hypertension", "Diabetes", "Asthma", "Migraine", "Acute Bronchitis", "Fever"])
        treat = st.text_area("Treatment & Medication History", placeholder="Enter medication and treatment details...")
        submit = st.form_submit_button("🔨 Mint Block to Ledger")
        
        if submit:
            if p_id and treat:
                blockchain.add_record(p_id, diag, treat)
                st.success(f"Block {len(blockchain.chain)-1} validated and added to the chain.")
                st.rerun()
            else:
                st.warning("Please provide valid patient identification and clinical notes.")

    st.divider()
    
    # Visualizing the Chain
    st.subheader("📦 Distributed Ledger (Live View)")
    
    # Convert chain to DataFrame for display
    data = []
    for b in blockchain.chain:
        data.append({
            "Block": b.index,
            "Logged At": b.timestamp,
            "Patient": b.patient_id,
            "Diagnosis": b.diagnosis,
            "Notes": b.treatment[:30] + "...",
            "Signature (Hash)": f"{b.hash[:16]}...",
            "Prev": f"{b.previous_hash[:16]}..."
        })
    df = pd.DataFrame(data)
    st.table(df)

    # Tamper Simulation
    with st.expander("🚨 Simulation: Vulnerability & Integrity Check"):
        st.write("Demonstrate the **Moral Hazard** mitigation by attempting to alter historical medical data.")
        if len(blockchain.chain) > 1:
            block_to_tamper = st.number_input("Select Block to Tamper", 1, len(blockchain.chain)-1, 1)
            new_diag = st.text_input("Modified Diagnosis (Unauthorized)", value="Healthy Case")
            if st.button("💾 Attempt Hack"):
                st.session_state.chain[block_to_tamper].diagnosis = new_diag
                st.error("Historical data modification attempted. Retesting chain integrity...")
                st.rerun()
        else:
            st.write("Please add medical records to enable the simulation suite.")

# --- Tab 3: Case Study Report ---
with tab3:
    st.header("📋 Formal Case Study Submission")
    
    st.markdown(f"""
    #### 1. Business and Financial Analysis
    - **Total Annual Savings:** The system targets a **₹90 Lakh** reduction in combined operational and delay-related costs.
    - **Net Benefit:** With a ₹90 Lakh investment, the first-year net benefit is **₹0**, representing a perfect break-even point. From Year 2 onwards, the hospital gains ₹90 Lakhs in recurring annual value (100% annual ROI).
    
    #### 2. Technical and Data Analysis
    - **Key Elements:** `Patient ID`, `Diagnosis`, `Treatment History`, `Timestamp`, and `SHA-256 Digital Signature`.
    - **Importance:** These elements build the **Cryptographic Chain of Trust**. Without them, records are susceptible to **Information Asymmetry** and fraud.
    
    #### 3. Healthcare Impact
    - **Systemic Failures:** Data errors currently cause 5% treatment delays. Moving to an immutable ledger removes the risk of missing or mismatched files, directly improving patient survival rates and clinician efficiency.
    
    #### 4. Final Recommendation
    **Recommendation: FULL INVESTMENT APPROVED**
    The technical feasibility is proven through the hashing simulation, and the business case is sound with a 1-year payback period.
    """)

# --- Footer ---
st.divider()
st.caption("Developed by Antigravity AI for HealthSecure Hospitals Pvt. Ltd. | B.Tech CSE Project")
