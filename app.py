import streamlit as st
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "amount": np.random.randint(10, 1000, 50),
    "risk_score": np.random.rand(50)
})

st.title("Risk Monitoring Dashboard")
st.line_chart(df['risk_score'])