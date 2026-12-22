
import streamlit as st
import plotly.express as px
import pandas as pd

from data_loader import validate_orders, load_uploaded_data
from analysis import analyze_returns, filter_by_region
from sample_data import create_sample_data
from exceptions import PipelineError


st.set_page_config(
    page_title="Retail Returns Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

.stApp {
    background: linear-gradient(135deg, #0b1020, #111a30);
    color: #edf2ff;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #111a2b;
    border-right: 1px solid #26344e;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif;
}

.hero {
    padding: 28px;
    border-radius: 18px;
    background: linear-gradient(120deg, #172d50, #293b65);
    border: 1px solid #435b83;
    margin-bottom: 25px;
}

.hero h1 {
    color: #ffffff;
    font-size: 34px;
    margin-bottom: 5px;
}

.hero p {
    color: #c4d4f1;
    font-size: 15px;
}

.metric-label {
    color: #9eb2d4;
    font-size: 13px;
}

div[data-testid="stMetric"] {
    background: #18243a;
    border: 1px solid #2c405f;
    padding: 18px;
    border-radius: 14px;
}

div[data-testid="stMetricValue"] {
    color: #ffffff;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 12px;
    color: #e7edff;
}

.stButton > button {
    border-radius: 9px;
    border: 1px solid #5274a8;
    background: #244b7c;
    color: white;
    font-weight: 600;
}

.stDownloadButton > button {
    border-radius: 9px;
    background: #176b68;
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>Retail Returns Intelligence</h1>
    <p>
        Analyse retail returns, validate datasets and discover
        regional patterns through interactive analytics.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.title("CONTROL PANEL")

st.sidebar.caption("Dataset Configuration")

data_source = st.sidebar.radio(
    "Choose data source",
    ["Sample Dataset", "Upload CSV"]
)

uploaded_file = None

if data_source == "Upload CSV":

    uploaded_file = st.sidebar.file_uploader(
        "Upload retail orders CSV",
        type=["csv"]
    )

    st.sidebar.info(
        "Required columns: order_id, region, return_status"
    )


# ---------------- DATA LOADING ----------------

try:

    if data_source == "Sample Dataset":

        df = validate_orders(create_sample_data())

    else:

        if uploaded_file is None:
            st.info(
                "Upload a retail orders CSV file from the sidebar "
                "to begin your analysis."
            )
            st.stop()

        df = load_uploaded_data(uploaded_file)

except PipelineError as err:

    st.error(f"Data processing error: {err}")
    st.stop()

except Exception as err:

    st.error("An unexpected application error occurred.")

    with st.expander("Technical error details"):
        st.exception(err)

    st.stop()


st.sidebar.success("Dataset loaded and validated successfully.")

st.sidebar.metric("Total dataset records", len(df))


# ---------------- REGION FILTER ----------------

regions = sorted(df["region"].unique().tolist())

selected_region = st.sidebar.selectbox(
    "Filter by region",
    ["All Regions"] + regions
)

filtered_df = filter_by_region(df, selected_region)

results = analyze_returns(filtered_df)


# ---------------- KPI METRICS ----------------

st.markdown(
    '<div class="section-title">Performance Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Orders",
    f"{results['total_orders']:,}"
)

col2.metric(
    "Returned Orders",
    f"{results['returned_orders']:,}"
)

col3.metric(
    "Return Rate",
    f"{results['return_rate']:.2f}%"
)

col4.metric(
    "Highest Return Region",
    results["top_region"] or "None",
    help="Region with the highest number of returned orders."
)


# ---------------- REGIONAL ANALYSIS ----------------

st.markdown(
    '<div class="section-title">Regional Return Analysis</div>',
    unsafe_allow_html=True
)

summary = results["region_summary"]

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    fig = px.bar(
        summary.sort_values("returns"),
        x="returns",
        y="region",
        orientation="h",
        text="returns",
        color="returns",
        color_continuous_scale="Tealgrn",
        template="plotly_dark",
        title="Returns by Region"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        coloraxis_showscale=False,
        margin=dict(l=10, r=10, t=55, b=10),
        xaxis_title="Number of Returns",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)


with chart_col2:

    status_counts = (
        filtered_df["return_status"]
        .value_counts()
        .reset_index()
    )

    status_counts.columns = ["Status", "Orders"]

    fig2 = px.pie(
        status_counts,
        names="Status",
        values="Orders",
        hole=0.65,
        color_discrete_sequence=["#20c997", "#5278dc"],
        template="plotly_dark",
        title="Returned vs Non-Returned Orders"
    )

    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=55, b=10)
    )

    st.plotly_chart(fig2, use_container_width=True)


# ---------------- REGION SUMMARY TABLE ----------------

st.markdown(
    '<div class="section-title">Regional Performance Table</div>',
    unsafe_allow_html=True
)

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)


# ---------------- TRANSACTION RECORDS ----------------

st.markdown(
    '<div class="section-title">Transaction Explorer</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Displaying {len(filtered_df)} records."
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)


# ---------------- DOWNLOAD REPORT ----------------

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Transactions",
    data=csv_data,
    file_name="retail_returns_report.csv",
    mime="text/csv"
)


# ---------------- FOOTER ----------------

st.markdown("---")

st.caption(
    "Retail Returns Intelligence | Python · Pandas · Streamlit · Plotly"
)

st.caption(
    "Educational project using synthetic sample data. "
    "Uploaded datasets are processed during the application session."
)
