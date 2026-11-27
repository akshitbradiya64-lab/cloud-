print("Welcome to Cloud Resource Monitoring System!")
print("My name is Akshit Bradiya")
print("My first Python Cloud Computing Project")


import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Cloud Monitoring Dashboard",
    page_icon="☁️",
    layout="wide"
)

# Dashboard title
st.title("☁️ Cloud Resource & Cost Monitoring Dashboard")
st.write("Monitor your cloud resources and estimated expenses.")

# Sample cloud resource data
data = {
    "Resource": ["Server 1", "Server 2", "Server 3", "Server 4"],
    "CPU Usage (%)": [45, 70, 30, 85],
    "Memory Usage (%)": [60, 75, 40, 90],
    "Storage (GB)": [120, 200, 80, 150],
    "Monthly Cost ($)": [25, 40, 15, 35]
}

df = pd.DataFrame(data)

# Calculate dashboard values
total_cost = df["Monthly Cost ($)"].sum()
average_cpu = df["CPU Usage (%)"].mean()
total_storage = df["Storage (GB)"].sum()
average_memory = df["Memory Usage (%)"].mean()

# Dashboard metrics
st.subheader("Cloud Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Monthly Cost", f"${total_cost}")
col2.metric("Average CPU Usage", f"{average_cpu:.1f}%")
col3.metric("Total Storage", f"{total_storage} GB")
col4.metric("Average Memory", f"{average_memory:.1f}%")

st.divider()

# Resource usage chart
st.subheader("CPU Usage by Server")

fig = px.bar(
    df,
    x="Resource",
    y="CPU Usage (%)",
    color="CPU Usage (%)",
    title="CPU Utilization"
)

st.plotly_chart(fig, use_container_width=True)

# Memory usage chart
st.subheader("Memory Usage by Server")

fig2 = px.bar(
    df,
    x="Resource",
    y="Memory Usage (%)",
    color="Memory Usage (%)",
    title="Memory Utilization"
)

st.plotly_chart(fig2, use_container_width=True)

# Cloud resource table
st.subheader("Cloud Resource Details")
st.dataframe(df, use_container_width=True)

# Download report
csv = df.to_csv(index=False)

st.download_button(
    label="Download Cloud Usage Report",
    data=csv,
    file_name="cloud_usage_report.csv",
    mime="text/csv"
)

st.success("Cloud Monitoring Dashboard is running successfully!")
