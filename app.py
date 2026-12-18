import streamlit as st
import pandas as pd
import plotly.express as px
import json
from pathlib import Path

st.set_page_config(
    page_title="Financial Data Governance",
    page_icon="📊",
    layout="wide"
)

BASE = Path(__file__).resolve().parent

# ------------------------------------------------------------------
# THEME / STYLING
# ------------------------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif;
}

/* Background */
.stApp {
    background:
        radial-gradient(900px 500px at 10% -10%, rgba(99,102,241,0.18), transparent 60%),
        radial-gradient(800px 500px at 100% 0%, rgba(32,180,134,0.12), transparent 60%),
        #0b0f1a;
    color: #e2e8f0;
}

[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1300px;
}

/* Headings */
h1, h2, h3 { letter-spacing: -0.02em; color: #f8fafc; }
h2 {
    font-weight: 700 !important;
    font-size: 1.6rem !important;
    margin-top: 0.5rem !important;
}
h3 {
    font-weight: 600 !important;
    font-size: 1.1rem !important;
    margin-top: 1.5rem !important;
    color: #cbd5e1 !important;
}

/* Hero */
.hero {
    position: relative;
    padding: 2.2rem 2.4rem;
    border-radius: 24px;
    margin-bottom: 1.8rem;
    background: linear-gradient(135deg, rgba(99,102,241,0.22), rgba(32,180,134,0.12));
    border: 1px solid rgba(255,255,255,0.08);
    overflow: hidden;
}
.hero::after {
    content: "";
    position: absolute;
    right: -80px; top: -80px;
    width: 260px; height: 260px;
    background: radial-gradient(circle, rgba(129,140,248,0.35), transparent 70%);
    filter: blur(10px);
}
.hero-badge {
    display: inline-block;
    padding: 4px 12px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #a5b4fc;
    background: rgba(99,102,241,0.15);
    border: 1px solid rgba(99,102,241,0.35);
    border-radius: 999px;
    margin-bottom: 0.9rem;
}
.hero-title {
    font-size: 2.3rem;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.03em;
    margin: 0;
    background: linear-gradient(90deg, #ffffff, #a5b4fc 70%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-sub {
    margin-top: 0.6rem;
    font-size: 1rem;
    color: #94a3b8;
}

/* KPI cards */
.kpi {
    position: relative;
    padding: 1.2rem 1.3rem;
    border-radius: 18px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(10px);
    transition: transform .2s ease, border-color .2s ease;
    overflow: hidden;
    margin-bottom: 1rem;
}
.kpi:hover {
    transform: translateY(-3px);
    border-color: var(--accent);
}
.kpi::before {
    content: "";
    position: absolute;
    left: 0; top: 0;
    width: 100%; height: 3px;
    background: var(--accent);
}
.kpi-label {
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: #94a3b8;
}
.kpi-value {
    margin-top: 0.4rem;
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #f8fafc;
}

/* Privacy chips */
.chip {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 0.95rem 1.1rem;
    margin-bottom: 0.7rem;
    border-radius: 14px;
    background: rgba(32,180,134,0.08);
    border: 1px solid rgba(32,180,134,0.28);
    color: #d1fae5;
    font-weight: 500;
}
.chip-dot {
    width: 22px; height: 22px;
    border-radius: 50%;
    background: #20b486;
    color: #04130d;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.8rem; font-weight: 800;
    flex-shrink: 0;
}

/* Charts + tables */
[data-testid="stPlotlyChart"] {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 0.5rem;
}
[data-testid="stDataFrame"] {
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    overflow: hidden;
}

/* Code block, JSON */
[data-testid="stCode"], [data-testid="stJson"] {
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px;
}

/* Buttons */
.stDownloadButton button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: #ffffff;
    border: none;
    border-radius: 12px;
    padding: 0.6rem 1.4rem;
    font-weight: 600;
    transition: transform .15s ease, box-shadow .15s ease;
}
.stDownloadButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(99,102,241,0.4);
    color: #ffffff;
    border: none;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: rgba(15,20,35,0.95);
    border-right: 1px solid rgba(255,255,255,0.06);
}
[data-testid="stSidebar"] [role="radiogroup"] { gap: 6px; }
[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 0.65rem 0.9rem;
    border-radius: 12px;
    border: 1px solid transparent;
    transition: background .15s ease, border-color .15s ease;
    width: 100%;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(99,102,241,0.12);
    border-color: rgba(99,102,241,0.3);
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, rgba(99,102,241,0.28), rgba(139,92,246,0.14));
    border-color: rgba(99,102,241,0.55);
}
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child { display: none; }

hr { border-color: rgba(255,255,255,0.08) !important; }
</style>
""",
    unsafe_allow_html=True
)


def kpi(label, value, accent="#6366f1"):
    return (
        f'<div class="kpi" style="--accent:{accent}">'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div>'
        f'</div>'
    )


def chip(text):
    return (
        f'<div class="chip"><div class="chip-dot">✓</div>{text}</div>'
    )


def style_fig(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#cbd5e1"),
        title=dict(font=dict(size=16, color="#f8fafc")),
        margin=dict(l=10, r=10, t=60, b=10),
        height=height,
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.05,
            xanchor="center",
            x=0.5
        )
    )
    fig.update_xaxes(gridcolor="rgba(148,163,184,0.12)", zeroline=False)
    fig.update_yaxes(gridcolor="rgba(148,163,184,0.12)", zeroline=False)
    return fig


# Load datasets
raw = pd.read_csv(BASE / "data/raw/transactions.csv")
clean = pd.read_csv(BASE / "data/processed/clean_transactions.csv")
rejected = pd.read_csv(BASE / "data/processed/rejected_transactions.csv")
quality = pd.read_csv(BASE / "data/processed/quality_report.csv")
metadata = pd.read_csv(BASE / "data/processed/metadata_catalog.csv")
masked = pd.read_csv(BASE / "data/processed/masked_transactions.csv")

with open(BASE / "data/processed/data_lineage.json") as file:
    lineage = json.load(file)

total = len(raw)
accepted = len(clean)
rejected_count = len(rejected)
quality_score = accepted / total * 100

st.markdown(
    '<div class="hero">'
    '<div class="hero-badge">Governance Dashboard</div>'
    '<div class="hero-title">Financial Transaction Data Governance</div>'
    '<div class="hero-sub">Data Quality, Management, Privacy &amp; Cloud Warehousing</div>'
    '</div>',
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Governance Overview",
        "Data Quality Monitoring",
        "Metadata Catalog",
        "Data Lineage & Privacy"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Developed by Keshav Khandelwal")

# PAGE 1
if page == "Governance Overview":

    st.header("Governance Overview")

    a, b, c, d = st.columns(4)

    a.markdown(kpi("Total Records", f"{total:,}", "#6366f1"), unsafe_allow_html=True)
    b.markdown(kpi("Accepted Records", f"{accepted:,}", "#20b486"), unsafe_allow_html=True)
    c.markdown(kpi("Quarantined Records", f"{rejected_count:,}", "#ef5350"), unsafe_allow_html=True)
    d.markdown(kpi("Post-ETL Pass Rate", f"{quality_score:.2f}%", "#f4b942"), unsafe_allow_html=True)

    left, right = st.columns(2)

    with left:
        status = clean["transaction_status"].value_counts().reset_index()
        status.columns = ["Status", "Count"]

        fig = px.pie(
            status,
            names="Status",
            values="Count",
            hole=0.6,
            title="Transaction Status",
            color="Status",
            color_discrete_map={
                "Success": "#20b486",
                "Failed": "#ef5350",
                "Pending": "#f4b942"
            }
        )
        fig.update_traces(
            textinfo="percent",
            marker=dict(line=dict(color="#0b0f1a", width=3))
        )
        fig = style_fig(fig)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        payments = clean["payment_method"].value_counts().reset_index()
        payments.columns = ["Payment Method", "Count"]

        fig = px.bar(
            payments,
            x="Payment Method",
            y="Count",
            title="Payment Method Distribution",
            color="Payment Method",
            color_discrete_sequence=[
                "#6366f1", "#8b5cf6", "#20b486",
                "#38bdf8", "#f4b942", "#ec4899"
            ]
        )
        fig.update_traces(marker_line_width=0)
        fig = style_fig(fig)
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Privacy-Protected Transactions")

    selected_status = st.multiselect(
        "Filter by transaction status",
        masked["transaction_status"].unique()
    )

    filtered = masked

    if selected_status:
        filtered = masked[
            masked["transaction_status"].isin(selected_status)
        ]

    st.dataframe(filtered, use_container_width=True)

# PAGE 2
elif page == "Data Quality Monitoring":

    st.header("Data Quality Monitoring")

    previous_valid = total - len(
        pd.read_csv(BASE / "data/processed/flagged_transactions.csv")
    )

    before = previous_valid / total * 100
    recovered = accepted - previous_valid

    a, b, c = st.columns(3)
    a.markdown(kpi("Raw Data Pass Rate", f"{before:.2f}%", "#ef5350"), unsafe_allow_html=True)
    b.markdown(kpi("Post-ETL Pass Rate", f"{quality_score:.2f}%", "#20b486"), unsafe_allow_html=True)
    c.markdown(kpi("Recovered Records", f"{recovered:,}", "#6366f1"), unsafe_allow_html=True)

    fig = px.bar(
        quality,
        x="Failed Records",
        y="Quality Check",
        orientation="h",
        color="Failed Records",
        title="Raw Data Quality Issues",
        color_continuous_scale=["#f4b942", "#ef5350", "#b91c1c"]
    )
    fig = style_fig(fig, height=420)
    fig.update_layout(coloraxis_showscale=False)
    fig.update_yaxes(categoryorder="total ascending")

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Quality Rules Report")
    st.dataframe(quality, use_container_width=True)

    st.subheader("Quarantine Failure Summary")

    issue_columns = [
        "missing_customer",
        "duplicate_transaction",
        "invalid_amount",
        "invalid_currency",
        "invalid_payment",
        "invalid_date"
    ]

    summary = rejected[issue_columns].sum().reset_index()
    summary.columns = ["Failure Reason", "Records"]

    st.dataframe(summary, use_container_width=True)

    st.download_button(
        "Download Quality Report",
        quality.to_csv(index=False),
        "quality_report.csv",
        "text/csv"
    )

# PAGE 3
elif page == "Metadata Catalog":

    st.header("Metadata Catalog")

    a, b, c = st.columns(3)
    a.markdown(kpi("Cataloged Columns", f"{len(metadata):,}", "#6366f1"), unsafe_allow_html=True)
    b.markdown(
        kpi(
            "Confidential Columns",
            f"{int((metadata['classification'] == 'Confidential').sum()):,}",
            "#f4b942"
        ),
        unsafe_allow_html=True
    )
    c.markdown(
        kpi(
            "Restricted Columns",
            f"{int((metadata['classification'] == 'Restricted').sum()):,}",
            "#ef5350"
        ),
        unsafe_allow_html=True
    )

    st.dataframe(metadata, use_container_width=True)

    st.download_button(
        "Download Metadata Catalog",
        metadata.to_csv(index=False),
        "metadata_catalog.csv",
        "text/csv"
    )

# PAGE 4
elif page == "Data Lineage & Privacy":

    st.header("Data Lineage & Privacy")

    st.graphviz_chart("""
    digraph {
        rankdir=TB;
        bgcolor="transparent";
        node [shape=box, style="rounded,filled", fillcolor="#1b2236",
              color="#6366f1", fontcolor="#e2e8f0", fontname="Helvetica",
              penwidth=1.5, margin="0.25,0.12"];
        edge [color="#64748b", penwidth=1.4];

        Raw -> Validation;
        Validation -> ETL;
        ETL -> Accepted;
        ETL -> Quarantine;
        Accepted -> Pseudonymization;
        Pseudonymization -> BigQuery;
        Pseudonymization -> Dashboard;
    }
    """)

    st.subheader("Data Lineage Metadata")
    st.json(lineage)

    st.subheader("Privacy Controls")

    p1, p2 = st.columns(2)
    p1.markdown(chip("Customer identifiers pseudonymized"), unsafe_allow_html=True)
    p1.markdown(chip("Transaction identifiers pseudonymized"), unsafe_allow_html=True)
    p2.markdown(chip("Exact amounts replaced with ranges"), unsafe_allow_html=True)
    p2.markdown(chip("Location removed from masked dataset"), unsafe_allow_html=True)

    st.subheader("Cloud Warehouse Destination")

    st.code(
        "financial-data-governance."
        "financial_governance.automated_transactions",
        language="sql"
    )

    st.caption(
        "The dashboard displays local processed files. "
        "BigQuery ingestion runs through the separate integration script."
    )
