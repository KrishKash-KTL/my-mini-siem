import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Mini-SIEM Dashboard", layout="wide")

def get_data(table):
    conn = sqlite3.connect('siem.db')
    df = pd.read_sql_query(f"SELECT * FROM {table} ORDER BY id DESC", conn)
    conn.close()
    return df

st.title("🛡️ Mini-SIEM Security Dashboard")
st.sidebar.header("Controls")

if st.sidebar.button("Run Log Ingestion & Detection"):
    import subprocess
    subprocess.run(["python", "generator.py"])
    subprocess.run(["python", "detector.py"])
    st.sidebar.success("Logs processed and analyzed!")

# Load Data
df_logs = get_data("logs")
df_alerts = get_data("alerts")

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Logs", len(df_logs))
col2.metric("Total Alerts", len(df_alerts))
col3.metric("High Severity", len(df_alerts[df_alerts['severity'] == 'HIGH']))

# Visuals
st.subheader("Alert Trends & Analysis")
c1, c2 = st.columns(2)

with c1:
    fig_sev = px.pie(df_alerts, names='severity', title="Alert Severity Distribution", color_discrete_sequence=['red', 'orange', 'blue'])
    st.plotly_chart(fig_sev, use_container_width=True)

with c2:
    fig_ip = px.bar(df_alerts['source_ip'].value_counts().reset_index(), x='source_ip', y='count', title="Top Offending IPs")
    st.plotly_chart(fig_ip, use_container_width=True)

st.subheader("Recent Security Alerts")
st.table(df_alerts.head(10))

st.subheader("Raw Log Feed")
st.dataframe(df_logs.head(20), use_container_width=True)