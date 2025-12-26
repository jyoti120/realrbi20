import streamlit as st
import pandas as pd
import requests
import matplotlib.pyplot as plt
import numpy as np

# ------------------------------
# Page Config
# ------------------------------
st.set_page_config(
    page_title="RBI Monitoring Simulator",
    layout="wide"
)

st.title("🏦 RBI Monitoring Simulator")

st.markdown("""
This app simulates how RBI may monitor:
- Bank Financial Health  
- Transactions & Fraud Indicators  
- RBI Compliance  
- Risk & Liquidity Metrics  

(Data source: IMF public data + RBI public datasets + simulations)
""")

# ------------------------------
# IMF DATA (Public API – Safe)
# ------------------------------
@st.cache_data
def fetch_imf_reserves():
    url = (
        "https://dataservices.imf.org/REST/SDMX_JSON.svc/"
        "CompactData/IFS/M.INR.IR"
    )
    r = requests.get(url)
    data = r.json()

    obs = data["CompactData"]["DataSet"]["Series"]["Obs"]
    df = pd.DataFrame(obs)
    df["TIME_PERIOD"] = pd.to_datetime(df["TIME_PERIOD"])
    df["OBS_VALUE"] = pd.to_numeric(df["OBS_VALUE"])
    return df

# ------------------------------
# 1. BANK FINANCIAL HEALTH
# ------------------------------
st.header("1️⃣ Banks’ Financial Health")

try:
    imf_df = fetch_imf_reserves()

    fig, ax = plt.subplots()
    ax.plot(imf_df["TIME_PERIOD"], imf_df["OBS_VALUE"])
    ax.set_title("India – Foreign Exchange Reserves (IMF)")
    ax.set_xlabel("Year")
    ax.set_ylabel("USD (Millions)")
    st.pyplot(fig)

except Exception as e:
    st.error("IMF data could not be loaded")

# ------------------------------
# 2. TRANSACTIONS & FRAUD
# ------------------------------
st.header("2️⃣ Transactions & Fraud Indicators")

fraud_rate = st.slider(
    "Simulated Fraud Rate (%)",
    min_value=0.0,
    max_value=5.0,
    value=1.0
)

if fraud_rate > 2.5:
    st.error("⚠️ High Fraud Risk Detected")
else:
    st.success("✅ Fraud Risk Within Limits")

st.metric(
    label="Current Fraud Rate",
    value=f"{fraud_rate:.2f} %"
)

# ------------------------------
# 3. RBI COMPLIANCE
# ------------------------------
st.header("3️⃣ Compliance with RBI Guidelines")

kyc = st.checkbox("KYC Compliance", value=True)
slr = st.checkbox("SLR / CRR Compliance", value=True)
reporting = st.checkbox("Timely Regulatory Reporting", value=True)

compliance_df = pd.DataFrame({
    "Requirement": ["KYC", "SLR/CRR", "Reporting"],
    "Status": [
        "Compliant" if kyc else "Non-Compliant",
        "Compliant" if slr else "Non-Compliant",
        "Compliant" if reporting else "Non-Compliant"
    ]
})

st.table(compliance_df)

# ------------------------------
# 4. RISK & LIQUIDITY
# ------------------------------
st.header("4️⃣ Risk & Liquidity Metrics")

liq_ratio = st.slider(
    "Liquidity Coverage Ratio (%)",
    min_value=50,
    max_value=200,
    value=110
)

st.metric(
    label="Liquidity Coverage Ratio",
    value=f"{liq_ratio} %",
    delta="Safe" if liq_ratio >= 100 else "Below Threshold"
)

# Simulated risk trend
risk_data = np.random.normal(0, 1, 20).cumsum()

fig2, ax2 = plt.subplots()
ax2.plot(risk_data)
ax2.set_title("Simulated Systemic Risk Trend")
st.pyplot(fig2)

# ------------------------------
# Footer
# ------------------------------
st.markdown("---")
st.caption("Educational Simulation • Uses Public IMF Data + RBI-style Metrics")
