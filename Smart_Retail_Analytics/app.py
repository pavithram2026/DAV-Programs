import streamlit as st
import pandas as pd
from pathlib import Path
from src.data_utils import load_data, clean_data
from src.analysis import build_kpis, category_summary, make_findings
from src.models import forecast_monthly_sales, segment_customers
from src.visuals import (
    apply_theme, metric_card, sales_trend_chart, category_chart,
    region_chart, correlation_chart, segment_chart
)

st.set_page_config(
    page_title="RetailIQ | Smart Retail Analytics",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)
apply_theme()

DEFAULT_DATA = Path(__file__).parent / "data" / "retail_sales.csv"
PAGES = [
    ("Overview", "⌂  Overview"),
    ("Data Explorer", "▦  Data Explorer"),
    ("Data Quality", "✓  Data Quality"),
    ("Sales Analysis", "↗  Sales Analysis"),
    ("Sales Forecast", "◷  Sales Forecast"),
    ("Customer Insights", "♙  Customer Insights"),
    ("Business Findings", "✧  Business Findings"),
]

if "active_page" not in st.session_state:
    st.session_state.active_page = "Overview"

with st.sidebar:
    st.markdown(
        '<div class="brand-mark">🛍️</div>'
        '<div class="brand-name">RetailIQ</div>'
        '<div class="brand-sub">SMART RETAIL ANALYTICS</div>',
        unsafe_allow_html=True
    )
    st.markdown('<div class="nav-caption">WORKSPACE · SCROLL TO NAVIGATE</div>', unsafe_allow_html=True)
    for page_name, page_label in PAGES:
        if st.button(
            page_label,
            key=f"nav_{page_name}",
            type="primary" if st.session_state.active_page == page_name else "secondary",
            use_container_width=True
        ):
            st.session_state.active_page = page_name
            st.rerun()

    st.markdown("---")
    st.markdown('<div class="nav-caption">YOUR DATA</div>', unsafe_allow_html=True)
    uploaded = st.file_uploader("Upload retail CSV", type=["csv"], help="Use a CSV containing Order Date and Sales columns.")
    if uploaded is not None:
        raw = pd.read_csv(uploaded)
        st.success(f"{len(raw):,} rows loaded")
    else:
        raw = load_data(DEFAULT_DATA)
        st.markdown('<div class="sidebar-note">Using the included sample dataset. Upload your own CSV whenever you are ready.</div>', unsafe_allow_html=True)
    st.markdown("---")
    st.caption("Retail intelligence workspace")
    st.caption("Python · Pandas · Plotly · Scikit-learn")

page = st.session_state.active_page

try:
    clean, quality = clean_data(raw)
except Exception as exc:
    st.error(f"Could not process this dataset: {exc}")
    st.info("Check that your CSV contains at least Order Date and Sales columns.")
    st.stop()

kpis = build_kpis(clean)

st.markdown(
    '<div class="topline"><div><div class="eyebrow">RETAIL PERFORMANCE INTELLIGENCE</div>'
    '<div style="font-size:13px;color:#7B8499;margin-top:3px">Your business, clearly understood.</div></div>'
    '<div style="font-size:12px;color:#7B8499">LIVE DATA WORKSPACE&nbsp;&nbsp; ●</div></div>',
    unsafe_allow_html=True
)

page_descriptions = {
    "Overview": ("Smart Retail Analytics", "A clear view of sales, profit and customer activity — all in one place."),
    "Data Explorer": ("Explore your data", "Search through the transactions and focus on the records that matter."),
    "Data Quality": ("Data quality centre", "Understand missing values, duplicates and the cleaning performed."),
    "Sales Analysis": ("Sales performance", "Compare monthly trends, product categories and regional contribution."),
    "Sales Forecast": ("Sales forecast", "Use historical monthly revenue to create a simple baseline prediction."),
    "Customer Insights": ("Know your customers", "Discover customer groups using Recency, Frequency and Monetary value."),
    "Business Findings": ("Insights to action", "Turn the patterns in your dataset into practical business recommendations."),
}
title, subtitle = page_descriptions[page]
st.markdown(
    f'<div class="hero"><div class="eyebrow">RETAILIQ / {page.upper()}</div>'
    f'<h1>{title}</h1><p>{subtitle}</p></div>',
    unsafe_allow_html=True
)

if page == "Overview":
    st.markdown('<div class="section-title">Business at a glance</div><div class="section-sub">A snapshot of your current retail dataset.</div>', unsafe_allow_html=True)
    cols = st.columns(4)
    labels = [
        ("Total Revenue", f"₹{kpis['revenue']:,.0f}"),
        ("Total Profit", f"₹{kpis['profit']:,.0f}"),
        ("Orders", f"{kpis['orders']:,}"),
        ("Customers", f"{kpis['customers']:,}")
    ]
    for col, (label, value) in zip(cols, labels):
        with col:
            metric_card(label, value)
    st.markdown("")
    left, right = st.columns([1.65, 1])
    with left:
        with st.container(border=True):
            st.markdown("### Revenue over time")
            st.plotly_chart(sales_trend_chart(clean), use_container_width=True)
    with right:
        with st.container(border=True):
            st.markdown("### Revenue by category")
            st.plotly_chart(category_chart(clean), use_container_width=True)
    left, right = st.columns([1, 1])
    with left:
        with st.container(border=True):
            st.markdown("### Regional performance")
            st.plotly_chart(region_chart(clean), use_container_width=True)
    with right:
        with st.container(border=True):
            st.markdown("### Business pulse")
            for item in make_findings(clean)[:4]:
                st.markdown(f'<div class="insight">{item}</div>', unsafe_allow_html=True)
    st.caption("All values are calculated from the currently selected dataset.")

elif page == "Data Explorer":
    st.markdown('<div class="section-title">Transaction explorer</div><div class="section-sub">Filter the dataset and inspect individual records.</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    regions = sorted(clean["Region"].dropna().unique()) if "Region" in clean else []
    categories = sorted(clean["Category"].dropna().unique()) if "Category" in clean else []
    with c1:
        region_filter = st.multiselect("Region", regions, default=regions)
    with c2:
        category_filter = st.multiselect("Category", categories, default=categories)
    with c3:
        rows_to_show = st.selectbox("Rows to display", [10, 25, 50, 100, 250], index=1)
    view = clean.copy()
    if "Region" in view:
        view = view[view["Region"].isin(region_filter)]
    if "Category" in view:
        view = view[view["Category"].isin(category_filter)]
    metric_card("Matching transactions", f"{len(view):,}", "Based on the selected filters")
    st.dataframe(view.head(rows_to_show), use_container_width=True, hide_index=True)
    st.download_button("⬇  Download filtered data", view.to_csv(index=False).encode("utf-8"), "filtered_retail_data.csv", "text/csv")

elif page == "Data Quality":
    st.markdown('<div class="section-title">Cleaning summary</div><div class="section-sub">A quick audit of the data before analysis.</div>', unsafe_allow_html=True)
    a, b, c = st.columns(3)
    with a:
        metric_card("Original rows", f"{len(raw):,}")
    with b:
        metric_card("Clean rows", f"{len(clean):,}")
    with c:
        metric_card("Duplicates removed", f"{quality['duplicates_removed']:,}")
    st.markdown("### Missing values before cleaning")
    missing = raw.isna().sum().reset_index()
    missing.columns = ["Column", "Missing values"]
    missing = missing[missing["Missing values"] > 0].sort_values("Missing values", ascending=False)
    if missing.empty:
        st.success("No missing values found in the uploaded dataset.")
    else:
        st.dataframe(missing, use_container_width=True, hide_index=True)
    st.markdown("### Cleaning actions")
    for action in quality["actions"]:
        st.markdown(f'<div class="insight">✓ {action}</div>', unsafe_allow_html=True)
    st.download_button("⬇  Download cleaned dataset", clean.to_csv(index=False).encode("utf-8"), "cleaned_retail_data.csv", "text/csv")

elif page == "Sales Analysis":
    c1, c2 = st.columns(2)
    with c1:
        with st.container(border=True):
            st.markdown("### Monthly revenue")
            st.plotly_chart(sales_trend_chart(clean), use_container_width=True)
    with c2:
        with st.container(border=True):
            st.markdown("### Category contribution")
            st.plotly_chart(category_chart(clean), use_container_width=True)
    c1, c2 = st.columns(2)
    with c1:
        with st.container(border=True):
            st.markdown("### Revenue by region")
            st.plotly_chart(region_chart(clean), use_container_width=True)
    with c2:
        with st.container(border=True):
            st.markdown("### Numeric correlation")
            st.plotly_chart(correlation_chart(clean), use_container_width=True)
    st.markdown("### Category performance table")
    st.dataframe(category_summary(clean), use_container_width=True, hide_index=True)
    st.markdown("### Statistical summary")
    st.dataframe(clean.select_dtypes("number").describe().T, use_container_width=True)

elif page == "Sales Forecast":
    st.write("A baseline Linear Regression model learns from historical monthly revenue and estimates the next three months. This is an educational demonstration, not a guaranteed business forecast.")
    forecast, metrics, error = forecast_monthly_sales(clean)
    if error:
        st.warning(error)
    else:
        m1, m2, m3 = st.columns(3)
        with m1:
            metric_card("Model", "Linear Regression", "Baseline forecasting model")
        with m2:
            metric_card("Test MAE", f"₹{metrics['mae']:,.0f}", "Average absolute test error")
        with m3:
            metric_card("Test R²", f"{metrics['r2']:.2f}", "Test-set fit score")
        with st.container(border=True):
            st.markdown("### Historical sales and forecast")
            st.plotly_chart(forecast, use_container_width=True)
        st.caption("The model uses a chronological train/test split. More historical data and additional business variables can improve reliability.")

elif page == "Customer Insights":
    st.write("K-Means groups customers using Recency, Frequency and Monetary value (RFM).")
    segmented, error = segment_customers(clean)
    if error:
        st.warning(error)
    else:
        c1, c2 = st.columns(2)
        with c1:
            metric_card("Customers grouped", f"{segmented['Customer ID'].nunique():,}")
        with c2:
            metric_card("Segments created", f"{segmented['Customer Segment'].nunique()}")
        with st.container(border=True):
            st.markdown("### Customer segment map")
            st.plotly_chart(segment_chart(segmented), use_container_width=True)
        st.markdown("### Segment profile")
        profile = segmented.groupby("Customer Segment", as_index=False).agg(
            Customers=("Customer ID", "count"),
            Average_Orders=("Frequency", "mean"),
            Average_Spend=("Monetary", "mean"),
            Average_Recency_Days=("Recency", "mean")
        )
        st.dataframe(profile.round(2), use_container_width=True, hide_index=True)
        st.markdown("### Customer-level results")
        st.dataframe(segmented.sort_values("Monetary", ascending=False), use_container_width=True, hide_index=True)
        st.download_button("⬇  Download customer segments", segmented.to_csv(index=False).encode("utf-8"), "customer_segments.csv", "text/csv")

elif page == "Business Findings":
    st.write("These findings are calculated from the current dataset. Use them as the basis for your project report.")
    for i, finding in enumerate(make_findings(clean), start=1):
        st.markdown(f'<div class="finding"><span class="finding-no">{i:02d}</span><div>{finding}</div></div>', unsafe_allow_html=True)
    st.markdown("### Recommended next steps")
    st.markdown("""
    - Review categories with low profit before increasing discounts.
    - Plan inventory using monthly demand patterns.
    - Create retention campaigns for valuable customers.
    - Compare regions to identify opportunities for growth.
    - Re-train and validate prediction models as new data arrives.
    """)
    st.caption("Recommendations are general decision-support suggestions; verify them against business context before acting.")

st.markdown("---")
st.caption("RetailIQ · Smart Retail Sales & Customer Insights Analytics System · Built with Python, Pandas, Plotly and Scikit-learn")
