import pandas as pd
import numpy as np

def build_kpis(df):
    revenue = float(df["Sales"].sum()) if "Sales" in df else 0
    profit = float(df["Profit"].sum()) if "Profit" in df else 0
    orders = int(df["Order ID"].nunique()) if "Order ID" in df else len(df)
    customers = int(df["Customer ID"].nunique()) if "Customer ID" in df else 0
    return {"revenue": revenue, "profit": profit, "orders": orders, "customers": customers}

def monthly_sales(df):
    if "Order Date" not in df or "Sales" not in df:
        return pd.DataFrame(columns=["Month","Sales"])
    temp = df.copy()
    temp["Month"] = pd.to_datetime(temp["Order Date"]).dt.to_period("M").dt.to_timestamp()
    return temp.groupby("Month", as_index=False)["Sales"].sum().sort_values("Month")

def category_summary(df):
    if "Category" not in df:
        return pd.DataFrame()
    metrics = {"Sales":("Sales","sum")}
    if "Profit" in df: metrics["Profit"] = ("Profit","sum")
    if "Quantity" in df: metrics["Quantity"] = ("Quantity","sum")
    out = df.groupby("Category", as_index=False).agg(**metrics)
    return out.sort_values("Sales", ascending=False)

def customer_summary(df):
    if "Customer ID" not in df:
        return pd.DataFrame()
    return df.groupby("Customer ID", as_index=False).agg(
        Orders=("Order ID","nunique") if "Order ID" in df else ("Sales","count"),
        Spend=("Sales","sum")
    ).sort_values("Spend", ascending=False)

def make_findings(df):
    findings = []
    if "Category" in df and "Sales" in df:
        by_cat = df.groupby("Category")["Sales"].sum()
        if len(by_cat):
            findings.append(f"{by_cat.idxmax()} is the highest-revenue category, contributing ₹{by_cat.max():,.0f} in sales.")
    if "Region" in df and "Sales" in df:
        by_region = df.groupby("Region")["Sales"].sum()
        if len(by_region):
            findings.append(f"{by_region.idxmax()} is the strongest region by revenue, with ₹{by_region.max():,.0f}.")
    if "Order Date" in df and "Sales" in df:
        m = monthly_sales(df)
        if len(m):
            best = m.loc[m["Sales"].idxmax()]
            findings.append(f"The strongest sales month is {best['Month'].strftime('%B %Y')}, with ₹{best['Sales']:,.0f} revenue.")
    if "Profit" in df and "Category" in df:
        p = df.groupby("Category")["Profit"].sum()
        if len(p):
            findings.append(f"{p.idxmax()} contributes the highest total profit at ₹{p.max():,.0f}.")
    if "Customer ID" in df and "Sales" in df:
        spend = df.groupby("Customer ID")["Sales"].sum()
        if len(spend):
            findings.append(f"The top customer generated ₹{spend.max():,.0f} in sales across the selected data.")
    if "Discount" in df and "Profit" in df:
        corr = df[["Discount","Profit"]].corr().iloc[0,1]
        if pd.notna(corr):
            direction = "negative" if corr < 0 else "positive"
            findings.append(f"Discount and profit have a {direction} correlation ({corr:.2f}); correlation alone does not prove causation.")
    while len(findings) < 5:
        findings.append("Review the filtered dataset and compare sales, order volume and profitability before making business decisions.")
    return findings[:6]
