import streamlit as st, pandas as pd, os, glob

st.title("🌍 Tamil Nadu Real-Time Disaster Monitoring Dashboard")

base = "Part3_Analytics_Alerts_UI/data"
sections = ["weather","airquality","earthquake","flood"]

for s in sections:
    files = glob.glob(f"{base}/{s}/*.parquet")
    if files:
        df = pd.concat([pd.read_parquet(f) for f in files])
        st.subheader(f"{s.title()} Data (Latest)")
        st.dataframe(df.tail(10))
