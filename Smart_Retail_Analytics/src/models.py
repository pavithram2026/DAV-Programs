import pandas as pd
import numpy as np
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def forecast_monthly_sales(df):
    if "Order Date" not in df or "Sales" not in df:
        return None, None, "Forecasting needs 'Order Date' and 'Sales' columns."
    temp = df.copy()
    temp["Order Date"] = pd.to_datetime(temp["Order Date"], errors="coerce")
    temp = temp.dropna(subset=["Order Date"])
    temp["Month"] = temp["Order Date"].dt.to_period("M").dt.to_timestamp()
    monthly = temp.groupby("Month")["Sales"].sum().reset_index().sort_values("Month")
    if len(monthly) < 6:
        return None, None, "At least six months of sales history are recommended for this demonstration."
    monthly["Time Index"] = np.arange(len(monthly))
    split = max(4, int(len(monthly) * 0.8))
    train, test = monthly.iloc[:split], monthly.iloc[split:]
    model = LinearRegression()
    model.fit(train[["Time Index"]], train["Sales"])
    if len(test):
        pred_test = model.predict(test[["Time Index"]])
        mae = mean_absolute_error(test["Sales"], pred_test)
        r2 = r2_score(test["Sales"], pred_test) if len(test) >= 2 else float("nan")
    else:
        mae, r2 = float("nan"), float("nan")
    all_model = LinearRegression().fit(monthly[["Time Index"]], monthly["Sales"])
    future_idx = np.arange(len(monthly), len(monthly)+3)
    future_dates = pd.date_range(monthly["Month"].max() + pd.offsets.MonthBegin(1), periods=3, freq="MS")
    future_values = np.maximum(0, all_model.predict(pd.DataFrame({"Time Index": future_idx})))
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=monthly["Month"], y=monthly["Sales"], mode="lines+markers", name="Actual sales", line=dict(color="#6C63FF", width=3)))
    fig.add_trace(go.Scatter(x=future_dates, y=future_values, mode="lines+markers", name="Forecast (next 3 months)", line=dict(color="#19B89A", width=3, dash="dash")))
    fig.update_layout(template="plotly_dark", height=390, margin=dict(l=10,r=10,t=30,b=10), yaxis_title="Revenue (₹)", xaxis_title="Month", legend=dict(orientation="h", y=1.12))
    return fig, {"mae":mae, "r2":r2}, None

def segment_customers(df):
    required = {"Customer ID","Order Date","Sales"}
    if not required.issubset(df.columns):
        return None, "Customer segmentation needs Customer ID, Order Date and Sales columns."
    temp = df.copy()
    temp["Order Date"] = pd.to_datetime(temp["Order Date"], errors="coerce")
    temp = temp.dropna(subset=["Order Date"])
    if temp["Customer ID"].nunique() < 3:
        return None, "At least three unique customers are needed for clustering."
    snapshot = temp["Order Date"].max() + pd.Timedelta(days=1)
    rfm = temp.groupby("Customer ID").agg(
        Recency=("Order Date", lambda x: (snapshot-x.max()).days),
        Frequency=("Order ID","nunique") if "Order ID" in temp else ("Sales","count"),
        Monetary=("Sales","sum")
    ).reset_index()
    features = rfm[["Recency","Frequency","Monetary"]].copy()
    features = np.log1p(features.clip(lower=0))
    scaled = StandardScaler().fit_transform(features)
    k = min(4, max(2, rfm["Customer ID"].nunique() // 10))
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    rfm["Cluster"] = model.fit_predict(scaled)
    spend_rank = rfm.groupby("Cluster")["Monetary"].mean().sort_values(ascending=False)
    names = {cluster: f"Segment {i+1}" for i, cluster in enumerate(spend_rank.index)}
    rfm["Customer Segment"] = rfm["Cluster"].map(names)
    return rfm.sort_values("Monetary", ascending=False), None
