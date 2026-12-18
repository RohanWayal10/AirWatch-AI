
from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_DIR / "app" / "data"
    / "india_pm25_dashboard.csv"
)
MODEL_PATH = (
    PROJECT_DIR / "models"
    / "airwatch_hgb_model.joblib"
)

st.set_page_config(
    page_title="AirWatch AI | Intelligence Platform",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM UI
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, #142d49 0%, transparent 40%),
        linear-gradient(135deg, #07111f, #0b1728 55%, #101d30);
    color: #e6f1ff;
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

section[data-testid="stSidebar"] {
    background: #0a1626;
    border-right: 1px solid #1c3550;
}

h1, h2, h3, p, label {
    color: #e6f1ff !important;
}

.airflow-banner {
    position: relative;
    overflow: hidden;
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #244967;
    background: linear-gradient(110deg, #10263d, #123b57, #10263d);
    margin-bottom: 25px;
}

.airflow-banner:before {
    content: "";
    position: absolute;
    inset: -50%;
    background: repeating-linear-gradient(
        115deg,
        transparent 0px,
        transparent 55px,
        rgba(70, 205, 255, 0.10) 57px,
        transparent 60px
    );
    animation: airflow 12s linear infinite;
}

.airflow-banner:after {
    content: "";
    position: absolute;
    width: 180px;
    height: 180px;
    right: 8%;
    top: -90px;
    border-radius: 50%;
    background: rgba(34, 211, 238, 0.13);
    filter: blur(35px);
}

@keyframes airflow {
    from { transform: translateX(-8%); }
    to   { transform: translateX(8%); }
}

.banner-content {
    position: relative;
    z-index: 2;
}

.banner-title {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #f1f8ff;
}

.banner-subtitle {
    color: #9fc4dd;
    font-size: 14px;
    margin-top: 8px;
}

.status-pill {
    display: inline-block;
    padding: 6px 12px;
    margin-top: 16px;
    border: 1px solid #287c85;
    border-radius: 20px;
    color: #73f0d0;
    font-size: 11px;
    letter-spacing: 1px;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #12263b, #102034);
    border: 1px solid #24415b;
    border-radius: 15px;
    padding: 18px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.15);
}

div[data-testid="stMetricLabel"] {
    color: #91b4d0 !important;
}

div[data-testid="stMetricValue"] {
    color: #f2f8ff !important;
}

div[data-testid="stSelectbox"] {
    background: #102238;
    border-radius: 10px;
}

.panel {
    background: #102136;
    border: 1px solid #203c57;
    border-radius: 15px;
    padding: 18px;
    margin: 10px 0;
}

.panel-title {
    color: #b9d8ee;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 8px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #24415b;
    border-radius: 12px;
}

hr {
    border-color: #203b55;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# DATA AND MODEL
# --------------------------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)

    df["value"] = pd.to_numeric(
        df["value"], errors="coerce"
    )

    df["datetime_local"] = pd.to_datetime(
        df["datetime_local"], errors="coerce"
    )

    df = df.dropna(
        subset=["station_name", "value", "datetime_local"]
    )

    return df.sort_values("datetime_local")


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    df = load_data()
    model = load_model()

except Exception as error:
    st.error(f"Unable to load project files: {error}")
    st.stop()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.markdown("## 🌍 AirWatch AI")
st.sidebar.caption("Environmental Intelligence Platform")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Station Analytics",
        "Data Quality"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("PROJECT STATUS")
st.sidebar.success("Dataset loaded")
st.sidebar.success("ML model loaded")
st.sidebar.info("Historical snapshot")

st.sidebar.markdown("---")
st.sidebar.caption("Powered by OpenAQ data")

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="airflow-banner">
    <div class="banner-content">
        <div class="banner-title">
            🌍 AirWatch AI
        </div>
        <div class="banner-subtitle">
            Multi-Station Air Pollution Intelligence
            & Next-Hour PM2.5 Forecasting
        </div>
        <div class="status-pill">
            ● HISTORICAL DATASET · ML MODEL READY
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# COMMON METRICS
# --------------------------------------------------

total_records = len(df)
total_stations = df["station_name"].nunique()
average_pm25 = df["value"].mean()
max_pm25 = df["value"].max()

# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.subheader("Platform Overview")
    st.caption("Air quality intelligence across monitored stations")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Observations", f"{total_records:,}")
    c2.metric("Stations", total_stations)
    c3.metric("Average PM2.5", f"{average_pm25:.1f} µg/m³")
    c4.metric("Maximum PM2.5", f"{max_pm25:.1f} µg/m³")

    st.markdown("---")

    left, right = st.columns([2, 1])

    with left:
        st.subheader("Station-wise PM2.5 Trend")

        selected_station = st.selectbox(
            "Choose monitoring station",
            sorted(df["station_name"].unique())
        )

        station_df = df[
            df["station_name"] == selected_station
        ].copy()

        station_df = (
            station_df.sort_values("datetime_local")
            .drop_duplicates("datetime_local")
        )

        # Reindex hourly to show missing-data gaps
        station_df = station_df.set_index("datetime_local")

        full_index = pd.date_range(
            start=station_df.index.min().floor("h"),
            end=station_df.index.max().ceil("h"),
            freq="h"
        )

        station_df = station_df.reindex(full_index)
        station_df.index.name = "datetime_local"
        station_df = station_df.reset_index()

        fig = px.line(
            station_df,
            x="datetime_local",
            y="value",
            labels={
                "datetime_local": "Date & Time",
                "value": "PM2.5 (µg/m³)"
            }
        )

        fig.update_traces(
            line=dict(color="#38c9ef", width=2),
            connectgaps=False,
            fill="tozeroy",
            fillcolor="rgba(56,201,239,0.08)"
        )

        fig.update_layout(
            height=370,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#c5d9ed",
            margin=dict(l=10, r=10, t=20, b=10),
            xaxis=dict(gridcolor="#20364d"),
            yaxis=dict(gridcolor="#20364d"),
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Station Snapshot")

        summary = (
            df.groupby("station_name")["value"]
            .agg(["mean", "max", "count"])
            .reset_index()
            .sort_values("mean", ascending=False)
        )

        st.dataframe(
            summary.head(8).rename(columns={
                "station_name": "Station",
                "mean": "Avg PM2.5",
                "max": "Maximum",
                "count": "Records"
            }),
            hide_index=True,
            use_container_width=True
        )

    st.markdown("---")

    st.subheader("Average PM2.5 Across Stations")

    station_summary = (
        df.groupby("station_name", as_index=False)["value"]
        .mean()
        .sort_values("value", ascending=True)
    )

    bar = px.bar(
        station_summary,
        x="value",
        y="station_name",
        orientation="h",
        labels={
            "value": "Average PM2.5 (µg/m³)",
            "station_name": "Station"
        }
    )

    bar.update_traces(
        marker_color="#21b9d6"
    )

    bar.update_layout(
        height=500,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#c5d9ed",
        xaxis=dict(gridcolor="#20364d"),
        yaxis=dict(gridcolor="#20364d")
    )

    st.plotly_chart(bar, use_container_width=True)

# --------------------------------------------------
# STATION ANALYTICS
# --------------------------------------------------

elif page == "Station Analytics":

    st.subheader("Station Analytics")
    st.caption("Detailed historical analysis for each monitoring station")

    selected_station = st.selectbox(
        "Select station",
        sorted(df["station_name"].unique())
    )

    station_df = df[
        df["station_name"] == selected_station
    ].sort_values("datetime_local")

    a, b, c = st.columns(3)

    a.metric("Average PM2.5", f"{station_df['value'].mean():.2f}")
    b.metric("Maximum PM2.5", f"{station_df['value'].max():.2f}")
    c.metric("Observations", len(station_df))

    fig = px.area(
        station_df,
        x="datetime_local",
        y="value",
        labels={
            "datetime_local": "Date & Time",
            "value": "PM2.5 (µg/m³)"
        }
    )

    fig.update_traces(
        line_color="#36c9ed",
        fillcolor="rgba(54,201,237,0.16)"
    )

    fig.update_layout(
        height=420,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#c5d9ed",
        xaxis=dict(gridcolor="#20364d"),
        yaxis=dict(gridcolor="#20364d")
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Recent Observations")

    st.dataframe(
        station_df[
            ["datetime_local", "value", "coverage_percent",
             "pm25_screening_flag", "investigation_flag"]
        ].tail(20).sort_values(
            "datetime_local", ascending=False
        ),
        hide_index=True,
        use_container_width=True
    )

# --------------------------------------------------
# DATA QUALITY
# --------------------------------------------------

elif page == "Data Quality":

    st.subheader("Data Quality Monitor")
    st.caption("Observation screening and investigation status")

    flags = (
        df["pm25_screening_flag"]
        .value_counts()
        .reset_index()
    )

    flags.columns = ["Screening Status", "Records"]

    left, right = st.columns(2)

    with left:
        fig = px.pie(
            flags,
            names="Screening Status",
            values="Records",
            hole=0.55
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#c5d9ed",
            height=330
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        investigation = (
            df.groupby(
                ["station_name", "investigation_flag"]
            )
            .size()
            .reset_index(name="records")
        )

        st.dataframe(
            investigation,
            hide_index=True,
            use_container_width=True
        )

    st.subheader("Investigation Records")

    review_df = df[
        df["investigation_flag"] == "review"
    ]

    st.metric("Records requiring investigation", len(review_df))

    st.dataframe(
        review_df[
            ["station_name", "datetime_local", "value",
             "pm25_screening_flag", "investigation_reason"]
        ],
        hide_index=True,
        use_container_width=True
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "AirWatch AI | Built with Python, Pandas, Plotly, "
    "Scikit-learn and Streamlit"
)

st.caption(
    "Historical observations only. This dashboard is not "
    "a live monitoring or official AQI service. "
    "Airflow animation is illustrative."
)
