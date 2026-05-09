import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="Shopify Pipeline Health",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1f2937;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #374151;
    }
    </style>
    """, unsafe_allow_html=True)

# Helper function to load data
def load_pipeline_data():
    if not os.path.exists("metadata.json"):
        st.error("Error: metadata.json not found!")
        return pd.DataFrame()
    with open("metadata.json", "r") as f:
        return pd.DataFrame(json.load(f))

# Load Data
df = load_pipeline_data()

# Header Section
st.title("🚀 Shopify Pipeline Observability Hub")
st.markdown("Monitor real-time ETL health and data ingestion metrics for Shopify analytics.")
st.divider()

if not df.empty:
    # Sidebar Filters
    st.sidebar.header("🔍 Filters")
    status_filter = st.sidebar.multiselect(
        "Filter by Status",
        options=df["status"].unique(),
        default=df["status"].unique()
    )
    
    filtered_df = df[df["status"].isin(status_filter)]
    
    # Top Metrics
    col1, col2, col3, col4 = st.columns(4)
    total_pipelines = len(df)
    success_count = len(df[df["status"] == "Success"])
    failed_count = len(df[df["status"] == "Failed"])
    total_rows = df["row_count"].sum()
    
    with col1:
        st.metric("Total Pipelines", total_pipelines)
    with col2:
        st.metric("Success Rate", f"{(success_count/total_pipelines)*100:.1f}%", delta=f"{success_count} Active")
    with col3:
        st.metric("Failures", failed_count, delta=f"-{failed_count}", delta_color="inverse")
    with col4:
        st.metric("Total Rows Processed", f"{total_rows:,}")

    st.divider()

    # Detailed View
    col_left, col_right = st.columns([2, 1])

    with col_left:
        st.subheader("📋 Pipeline Status Overview")
        # Styling the dataframe
        def color_status(val):
            color = '#059669' if val == 'Success' else '#dc2626'
            return f'color: {color}; font-weight: bold'

        st.dataframe(
            filtered_df.style.map(color_status, subset=['status']),
            use_container_width=True,
            hide_index=True
        )

    with col_right:
        st.subheader("📊 Ingestion Volume")
        st.bar_chart(filtered_df.set_index("pipeline")["row_count"])

    # Alerts Section
    if failed_count > 0:
        st.subheader("⚠️ Critical Alerts")
        failures = df[df["status"] == "Failed"]
        for _, row in failures.iterrows():
            st.error(f"**FAILURE DETECTED:** {row['pipeline']} failed on {row['last_run']}. Action required.")
else:
    st.warning("No data available to display.")

# Footer
st.divider()
st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Powered by Groq Llama 3.1")
