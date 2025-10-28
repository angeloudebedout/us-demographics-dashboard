# streamlit_app.py
# Author: Angelou de Bedout
# Project: US State Demographics Dashboard (Intro Version)
# Description: Interactive Streamlit demo for exploring state-level data from state_data.csv

import streamlit as st
import pandas as pd

# ==============================
# 🎯 PAGE CONFIGURATION
# ==============================
st.set_page_config(
    page_title="US Demographics Dashboard",
    page_icon="📊",
    layout="wide",
)

# ==============================
# 🏷️ HEADER
# ==============================
st.title("📊 Demo Streamlit App")
st.markdown("### 🗺️ **Exploring US State Demographics**")
st.caption("A simple and interactive Streamlit app for displaying and summarizing demographic data from `state_data.csv`.")

st.divider()

# ==============================
# 🧩 LOAD DATA
# ==============================
st.subheader("📥 Load Dataset")

try:
    df = pd.read_csv("state_data.csv")
    st.success("✅ Data loaded successfully!")
except FileNotFoundError:
    st.error("⚠️ Could not find `state_data.csv`. Please make sure it’s located in the same folder as this script.")
    st.stop()

# Display data preview
st.dataframe(df, use_container_width=True)

# ==============================
# 📈 DATA SUMMARY
# ==============================
st.subheader("📊 Quick Statistical Summary")
st.write(df.describe())

st.divider()

# ==============================
# 🎚️ INTERACTIVE FILTERS
# ==============================
st.subheader("🎛️ Interactive Filters")

col1, col2 = st.columns(2)

with col1:
    states = sorted(df["State"].unique())
    selected_state = st.selectbox("🌎 Select a State:", states)

with col2:
    demographics = [col for col in df.columns if col not in ["State", "Year", "State Abbrev"]]
    selected_demo = st.selectbox("📉 Select a Demographic:", demographics)

filtered_df = df[df["State"] == selected_state]

st.markdown(f"### 🔎 Data for **{selected_state}** — *{selected_demo}*")
st.dataframe(filtered_df, use_container_width=True)

st.divider()

# ==============================
# 🧾 FOOTER
# ==============================
st.caption("Made using [Streamlit](https://streamlit.io) · Author: **Angelou de Bedout**")
