import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

PALETTE = ["#2563EB", "#0EA5E9", "#14B8A6", "#6366F1", "#F59E0B", "#EC4899"]

def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');

    :root { color-scheme: light; }
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #F4F8FF; color: #172554; }
    [data-testid="stHeader"] { background: rgba(244,248,255,.96); }

    /* Clean white sidebar with its own vertical scroll area */
    [data-testid="stSidebar"] {
        background: #FFFFFF;
        border-right: 1px solid #DCE7F7;
        min-width: 280px;
    }
    [data-testid="stSidebar"] > div:first-child {
        height: 100vh;
        max-height: 100vh;
        overflow-y: auto !important;
        overflow-x: hidden;
        padding: 1.25rem 1rem 2rem;
        scrollbar-width: thin;
        scrollbar-color: #A9C5F5 #F2F6FD;
    }
    [data-testid="stSidebar"] > div:first-child::-webkit-scrollbar { width: 7px; }
    [data-testid="stSidebar"] > div:first-child::-webkit-scrollbar-track { background: #F2F6FD; }
    [data-testid="stSidebar"] > div:first-child::-webkit-scrollbar-thumb { background: #A9C5F5; border-radius: 10px; }
    [data-testid="stSidebar"] * { color: #243B63; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #64748B; }
    [data-testid="stSidebar"] .stButton { margin: 4px 0; }
    [data-testid="stSidebar"] .stButton button {
        width: 100%;
        text-align: left;
        justify-content: flex-start;
        border: 1px solid transparent;
        border-radius: 11px;
        background: transparent;
        color: #425979;
        padding: 11px 13px;
        font-weight: 650;
        min-height: 44px;
        transition: background .18s ease, border-color .18s ease;
    }
    [data-testid="stSidebar"] .stButton button:hover {
        background: #EFF6FF;
        border-color: #D6E7FF;
        color: #1D4ED8;
    }
    [data-testid="stSidebar"] .stButton button[kind="primary"] {
        background: #E8F1FF;
        border: 1px solid #BBD4FF;
        color: #1746A2;
        box-shadow: inset 3px 0 0 #2563EB;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploader"] section {
        background: #F7FAFF;
        border: 1px dashed #A9C5F5;
        border-radius: 12px;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploader"] small { color: #64748B; }

    .block-container { padding-top: 1.8rem; padding-bottom: 3rem; max-width: 1500px; }
    .brand-mark {
        width: 44px; height: 44px; display: inline-flex; align-items: center;
        justify-content: center; border-radius: 14px; font-size: 22px;
        background: #E8F1FF; border: 1px solid #D5E5FF; margin-bottom: 10px;
    }
    .brand-name { font-family: Manrope,sans-serif; font-size: 23px; font-weight: 800; color:#15366F; margin:0; }
    .brand-sub { font-size: 10px; letter-spacing: 1.55px; color:#7790B5; font-weight:800; margin-top:3px; }
    .nav-caption { font-size:10px; letter-spacing:1.6px; font-weight:800; color:#8AA0BF; margin:22px 0 8px 5px; }
    .sidebar-note { background:#F2F7FF; border:1px solid #DCE9FC; border-radius:12px; padding:12px; color:#526987; font-size:12px; line-height:1.55; }

    .topline { display:flex; justify-content:space-between; align-items:center; margin-bottom:18px; }
    .eyebrow { color:#2563EB; font-size:10px; letter-spacing:1.8px; font-weight:800; }
    .hero {
        padding: 29px 32px; border-radius: 20px; margin: 0 0 24px;
        background: linear-gradient(115deg,#EAF3FF 0%,#F5FAFF 58%,#E5F7FF 100%);
        border: 1px solid #D7E8FF;
        box-shadow: 0 10px 28px rgba(37,99,235,.07);
    }
    .hero h1 { font-family:Manrope,sans-serif; font-size:31px; line-height:1.2; margin:7px 0 8px; color:#15366F; }
    .hero p { color:#536B8B; margin:0; font-size:14px; }
    .hero .eyebrow { color:#2563EB; }
    .section-title { font-family:Manrope,sans-serif; color:#183B70; font-weight:800; font-size:19px; margin:4px 0 12px; }
    .section-sub { color:#6B7F9D; font-size:13px; margin-top:-7px; margin-bottom:15px; }
    .metric {
        background:#FFFFFF; border:1px solid #DFE9F7; border-radius:16px;
        padding:18px 19px; min-height:116px;
        box-shadow:0 5px 18px rgba(34,76,135,.055);
    }
    .metric-label { color:#617795; font-size:12px; font-weight:700; }
    .metric-value { font-family:Manrope,sans-serif; color:#1746A2; font-size:25px; font-weight:800; margin-top:9px; }
    .metric-foot { color:#91A2BA; font-size:11px; margin-top:4px; }
    .panel {
        background:#FFFFFF; border:1px solid #DFE9F7; border-radius:16px;
        padding:16px 18px; box-shadow:0 5px 18px rgba(34,76,135,.045);
        margin-bottom:16px;
    }
    .insight { background:#EFF8FF; border-left:3px solid #0EA5E9; padding:12px 14px; border-radius:9px; margin:9px 0; color:#34516F; font-size:13px; }
    .finding { display:flex; gap:14px; align-items:flex-start; background:#FFFFFF; border:1px solid #DFE9F7; padding:15px; border-radius:13px; margin:10px 0; color:#344B6A; box-shadow:0 3px 12px rgba(34,76,135,.035); }
    .finding-no { background:#E8F1FF; color:#1D4ED8; border-radius:8px; padding:5px 8px; font-weight:800; }
    h1,h2,h3,h4 { font-family:Manrope,sans-serif; color:#183B70; }
    p, label, .stMarkdown { color:#334B6B; }
    [data-testid="stMetric"] { background:#FFFFFF; border:1px solid #DFE9F7; padding:13px; border-radius:13px; }
    [data-testid="stDataFrame"] { border:1px solid #DFE9F7; border-radius:12px; overflow:hidden; }
    .stDownloadButton button, .stButton button { border-radius:10px; font-weight:700; }
    .stDownloadButton button { background:#2563EB; color:white; border:1px solid #2563EB; }
    .stDownloadButton button:hover { background:#1D4ED8; color:white; border-color:#1D4ED8; }
    div[data-baseweb="select"] > div { background:#FFFFFF; border-color:#CBD9EC; }
    input, textarea { background:#FFFFFF !important; color:#1E3557 !important; }
    hr { border-color:#E1EAF6; }
    </style>
    """, unsafe_allow_html=True)

def metric_card(label, value, foot="From selected dataset"):
    st.markdown(
        f'<div class="metric"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div><div class="metric-foot">{foot}</div></div>',
        unsafe_allow_html=True
    )

def _layout(fig, height=350):
    fig.update_layout(
        template="plotly_white", height=height,
        margin=dict(l=12,r=12,t=28,b=12),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#566078", family="DM Sans"),
        colorway=PALETTE,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        xaxis=dict(showgrid=True, gridcolor="#EDF0F6", zeroline=False),
        yaxis=dict(showgrid=True, gridcolor="#EDF0F6", zeroline=False),
    )
    return fig

def sales_trend_chart(df):
    d = df.copy()
    d["Month"] = pd.to_datetime(d["Order Date"]).dt.to_period("M").dt.to_timestamp()
    m = d.groupby("Month", as_index=False)["Sales"].sum()
    fig = px.area(m, x="Month", y="Sales", markers=True, color_discrete_sequence=[PALETTE[0]])
    fig.update_traces(line=dict(width=3), fillcolor="rgba(102,88,245,.10)")
    return _layout(fig, 360)

def category_chart(df):
    if "Category" not in df:
        return _layout(go.Figure())
    c = df.groupby("Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=True)
    fig = px.bar(c, x="Sales", y="Category", orientation="h", color="Category", color_discrete_sequence=PALETTE)
    fig.update_layout(showlegend=False)
    fig.update_traces(marker_line_width=0, marker_cornerradius=6)
    return _layout(fig, 330)

def region_chart(df):
    if "Region" not in df:
        return _layout(go.Figure())
    r = df.groupby("Region", as_index=False)["Sales"].sum()
    fig = px.pie(r, names="Region", values="Sales", hole=.68, color_discrete_sequence=PALETTE)
    fig.update_traces(textposition="outside", textinfo="percent+label", hole=0.68)
    return _layout(fig, 330)

def correlation_chart(df):
    numeric = df.select_dtypes("number")
    if numeric.shape[1] < 2:
        return _layout(go.Figure())
    corr = numeric.corr(numeric_only=True)
    return _layout(px.imshow(corr, text_auto=".2f", color_continuous_scale="Purples", aspect="auto"), 330)

def segment_chart(df):
    fig = px.scatter(
        df, x="Frequency", y="Monetary", color="Customer Segment",
        size="Recency", hover_name="Customer ID", color_discrete_sequence=PALETTE
    )
    fig.update_traces(marker=dict(opacity=.78, line=dict(width=1,color="white")))
    return _layout(fig, 400)
