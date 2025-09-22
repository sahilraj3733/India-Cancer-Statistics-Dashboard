import streamlit as st
import pandas as pd
from PIL import Image

# Page config
st.set_page_config(page_title="India Cancer Dashboard", layout="wide")

# Title
st.title("Cancer Statistics in India - 2022")

# Top summary cards
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("### :blue[Number of new cases]")
    st.markdown("## <span style='color:blue;font-size:36px;'>1,413,316</span>", unsafe_allow_html=True)

with col2:
    st.markdown("### :red[Number of deaths]")
    st.markdown("## <span style='color:red;font-size:36px;'>916,827</span>", unsafe_allow_html=True)

with col3:
    st.markdown("### :green[Number of prevalent cases (5-year)]")
    st.markdown("## <span style='color:green;font-size:36px;'>3,258,518</span>", unsafe_allow_html=True)

st.markdown("---")
st.header("📊 Statistics at a Glance - 2022")

# Table

df = pd.read_csv("all_cancers_combined.csv")
st.dataframe(df, use_container_width=True)

# Display table with styling
st.dataframe(df.style.set_properties(**{
    'background-color': 'white',
    'color': 'black',
    'border-color': 'lightgray'
}).set_table_styles([
    {'selector': 'th', 'props': [('background-color', '#f0f2f6'), ('color', 'black')]}
]), use_container_width=True)

st.markdown("---")

# Map Image (placeholder, static)
st.subheader("🗺️ Geographic Context")
col_map, _ = st.columns([2, 1])
with col_map:
    st.image("Screenshot 2025-04-10 173459.png", caption="India's location and cancer distribution context (from GLOBOCAN)")

# Footer
st.markdown("---")
st.caption("📊 Data Source: GLOBOCAN 2022 (India) – Visualized by Streamlit")
