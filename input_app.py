import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px

# ======================================================
# PAGE CONFIGURATION
# ======================================================
st.set_page_config(
    page_title="U.S. State Data Explorer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 U.S. State Data Explorer")
st.caption("Visualize population and income trends by state")

# ======================================================
# DATA LOADING
# ======================================================
@st.cache_data
def load_data():
    return pd.read_csv("state_data.csv")

df = load_data()

# ======================================================
# SIDEBAR CONTROLS
# ======================================================
st.sidebar.header("🔎 Filters")

# 1️⃣ Select a state
states = sorted(df["State"].unique())
selected_state = st.sidebar.selectbox("Select a state:", states)

# 2️⃣ Select year range
min_year = int(df["Year"].min())
max_year = int(df["Year"].max())
year_range = st.sidebar.slider(
    "Select year range:",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

# 3️⃣ Choose which chart(s) to show
chart_choice = st.sidebar.radio(
    "Select chart to view:",
    ["Population", "Median Income", "Both"]
)

# ======================================================
# DATA FILTERING
# ======================================================
filtered_df = df[
    (df["State"] == selected_state)
    & (df["Year"].between(year_range[0], year_range[1]))
]

st.write(f"✅ Showing data for **{selected_state}** from **{year_range[0]}** to **{year_range[1]}**")

# ======================================================
# KPI METRICS
# ======================================================
if not filtered_df.empty:
    latest_year = int(filtered_df["Year"].max())
    latest_row = filtered_df[filtered_df["Year"] == latest_year].iloc[0]

    col1, col2 = st.columns(2)
    col1.metric(
        label=f"Population ({latest_year})",
        value=f"{int(latest_row['Total Population']):,}"
    )
    col2.metric(
        label=f"Median Income ({latest_year})",
        value=f"${int(latest_row['Median Household Income']):,}"
    )
else:
    st.warning("No data for this selection. Try adjusting the year range.")

# ======================================================
# TABLE PREVIEW
# ======================================================
st.subheader("📄 Filtered Data")
st.dataframe(filtered_df)

# ======================================================
# CHARTS (Altair)
# ======================================================
# Population chart
pop_chart = (
    alt.Chart(filtered_df)
    .mark_line(point=True, color="steelblue")
    .encode(
        x=alt.X("Year:O", title="Year"),
        y=alt.Y("Total Population:Q", title="Total Population"),
        tooltip=["Year", "Total Population"]
    )
)

# Income chart
income_chart = (
    alt.Chart(filtered_df)
    .mark_line(point=True, color="orange")
    .encode(
        x=alt.X("Year:O", title="Year"),
        y=alt.Y("Median Household Income:Q", title="Median Income"),
        tooltip=["Year", "Median Household Income"]
    )
)

# Display chosen chart(s)
if chart_choice == "Population":
    st.subheader(f"📈 Population Growth in {selected_state}")
    st.altair_chart(pop_chart, use_container_width=True)

elif chart_choice == "Median Income":
    st.subheader(f"💵 Median Household Income in {selected_state}")
    st.altair_chart(income_chart, use_container_width=True)

else:  # Both
    st.subheader(f"📊 Population and Income Trends in {selected_state}")
    col1, col2 = st.columns(2)
    with col1:
        st.altair_chart(pop_chart, use_container_width=True)
    with col2:
        st.altair_chart(income_chart, use_container_width=True)

# ======================================================
# MAP VISUALIZATION (Plotly)
# ======================================================
st.subheader(f"🗺️ Map View for {selected_state}")

state_coords = {
    "Alabama": [32.8067, -86.7911], "Alaska": [61.3707, -152.4044],
    "Arizona": [33.7298, -111.4312], "Arkansas": [34.9697, -92.3731],
    "California": [36.1162, -119.6816], "Colorado": [39.0598, -105.3111],
    "Connecticut": [41.5978, -72.7554], "Delaware": [39.3185, -75.5071],
    "Florida": [27.7663, -81.6868], "Georgia": [33.0406, -83.6431],
    "Hawaii": [21.0943, -157.4983], "Idaho": [44.2405, -114.4788],
    "Illinois": [40.3495, -88.9861], "Indiana": [39.8494, -86.2583],
    "Iowa": [42.0115, -93.2105], "Kansas": [38.5266, -96.7265],
    "Kentucky": [37.6681, -84.6701], "Louisiana": [31.1695, -91.8678],
    "Maine": [44.6939, -69.3819], "Maryland": [39.0639, -76.8021],
    "Massachusetts": [42.2302, -71.5301], "Michigan": [43.3266, -84.5361],
    "Minnesota": [45.6945, -93.9002], "Mississippi": [32.7416, -89.6787],
    "Missouri": [38.4561, -92.2884], "Montana": [46.9219, -110.4544],
    "Nebraska": [41.1254, -98.2681], "Nevada": [38.3135, -117.0554],
    "New Hampshire": [43.4525, -71.5639], "New Jersey": [40.2989, -74.5210],
    "New Mexico": [34.8405, -106.2485], "New York": [42.1657, -74.9481],
    "North Carolina": [35.6301, -79.8064], "North Dakota": [47.5289, -99.7840],
    "Ohio": [40.3888, -82.7649], "Oklahoma": [35.5653, -96.9289],
    "Oregon": [44.5720, -122.0709], "Pennsylvania": [40.5908, -77.2098],
    "Rhode Island": [41.6809, -71.5118], "South Carolina": [33.8569, -80.9450],
    "South Dakota": [44.2998, -99.4388], "Tennessee": [35.7478, -86.6923],
    "Texas": [31.0545, -97.5635], "Utah": [40.1500, -111.8624],
    "Vermont": [44.0459, -72.7107], "Virginia": [37.7693, -78.1700],
    "Washington": [47.4009, -121.4905], "West Virginia": [38.4912, -80.9545],
    "Wisconsin": [44.2685, -89.6165], "Wyoming": [42.7559, -107.3025]
}

if selected_state in state_coords:
    lat, lon = state_coords[selected_state]
    df_map = pd.DataFrame([[lat, lon]], columns=["lat", "lon"])
    st.map(df_map, zoom=4)

    st.subheader("📈 Population Bubble (Plotly)")
    pop_bubble = px.scatter_geo(
        filtered_df,
        locations=["United States"] * len(filtered_df),
        locationmode="country names",
        size="Total Population",
        color="Year",
        projection="natural earth",
        title=f"Population Growth of {selected_state} Over Time"
    )
    st.plotly_chart(pop_bubble, use_container_width=True)
else:
    st.info("Map not available for this state.")

# ======================================================
# FOOTER
# ======================================================
st.markdown(
    "<div style='text-align:center; opacity:0.7; font-size:0.9em;'>"
    "Step 5 — Maps + Deployment Ready • Streamlit Workshop</div>",
    unsafe_allow_html=True
)


