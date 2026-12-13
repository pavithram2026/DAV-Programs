import pandas as pd
import numpy as np

def load_data(path):
    df = pd.read_csv(path)
    return df

def clean_data(df):
    """Return a cleaned copy and a simple quality audit."""
    data = df.copy()
    original_rows = len(data)
    actions = []
    duplicates_removed = int(data.duplicated().sum())
    if duplicates_removed:
        data = data.drop_duplicates()
        actions.append(f"Removed {duplicates_removed} duplicate rows.")
    else:
        actions.append("No duplicate rows were found.")

    if "Order Date" in data.columns:
        data["Order Date"] = pd.to_datetime(data["Order Date"], errors="coerce")
        invalid_dates = int(data["Order Date"].isna().sum())
        if invalid_dates:
            data = data.dropna(subset=["Order Date"])
            actions.append(f"Removed {invalid_dates} rows with invalid or missing order dates.")
        else:
            actions.append("Converted Order Date to a valid date format.")

    for col in ["Sales", "Profit", "Quantity", "Discount"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")
            if data[col].isna().any():
                if col in ["Sales", "Quantity"]:
                    before = int(data[col].isna().sum())
                    data = data.dropna(subset=[col])
                    actions.append(f"Removed {before} rows with missing {col}.")
                else:
                    median = data[col].median()
                    data[col] = data[col].fillna(0 if pd.isna(median) else median)
                    actions.append(f"Filled missing {col} values using the median.")

    for col in data.select_dtypes(include="object").columns:
        missing = int(data[col].isna().sum())
        if missing:
            data[col] = data[col].fillna("Unknown")
            actions.append(f"Filled {missing} missing values in {col} with 'Unknown'.")

    if "Sales" in data.columns:
        before = len(data)
        data = data[data["Sales"] >= 0]
        removed = before - len(data)
        if removed:
            actions.append(f"Removed {removed} rows with negative sales.")
    if not actions:
        actions.append("No cleaning was required.")
    return data, {"duplicates_removed": duplicates_removed, "original_rows": original_rows, "actions": actions}

def get_data_quality(df):
    return {"rows": len(df), "missing": df.isna().sum().to_dict(), "duplicates": int(df.duplicated().sum())}
