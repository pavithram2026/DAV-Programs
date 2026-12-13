# Smart Retail Sales & Customer Insights Analytics System

A beginner-friendly Data Analytics and Visualization mini-project built with Python, Pandas, Plotly, Scikit-learn and Streamlit.

## Features
- Upload your own retail CSV dataset
- Included fictional sample dataset
- Data cleaning: duplicates, missing values, invalid dates and negative sales
- KPI overview: revenue, profit, orders and customers
- Exploratory analysis and statistical summary
- Interactive Plotly charts
- Monthly sales forecasting with Linear Regression
- Customer segmentation using K-Means and RFM features
- Automatically calculated business findings
- Download cleaned data and customer segments

## Requirements
- Windows 10/11
- Python 3.10 or newer (Python 3.11 or 3.12 recommended)
- VS Code with Python extension

## Run in VS Code (Windows)

1. Extract the ZIP file.
2. Open the extracted `Smart_Retail_Analytics` folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:

   `python -m venv .venv`

5. Activate it in PowerShell:

   `.\.venv\Scripts\Activate.ps1`

   If PowerShell blocks activation, run this for the current terminal only:

   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

   Then activate again. Alternatively, use Command Prompt:

   `.venv\Scripts\activate.bat`

6. Install packages:

   `python -m pip install --upgrade pip`

   `pip install -r requirements.txt`

7. Start the dashboard:

   `python -m streamlit run app.py`

8. Streamlit opens the dashboard in your browser, usually at `http://localhost:8501`.

## Dataset
The included `data/retail_sales.csv` is synthetic demonstration data generated for this project. It is not real customer or company data. You can upload another CSV from the sidebar.

For a custom dataset, the most useful columns are:
- `Order Date`
- `Sales`
- `Customer ID`
- `Order ID`
- `Profit`
- `Quantity`
- `Category`
- `Region`

The app needs `Order Date` and `Sales` for forecasting. It needs `Customer ID`, `Order Date` and `Sales` for customer segmentation.

## Project structure

```text
Smart_Retail_Analytics/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── retail_sales.csv
├── src/
│   ├── __init__.py
│   ├── data_utils.py
│   ├── analysis.py
│   ├── models.py
│   └── visuals.py
└── reports/
```

## Academic note
This is a complete working starter implementation. Before submission, understand each module, test it with your faculty's preferred dataset, document actual results, and be prepared to explain the model limitations. The included linear regression is a simple baseline, not a guarantee of future sales. K-Means segments are exploratory groups, not fixed customer labels.

## Troubleshooting
- If `python` is not recognized, install Python and select **Add Python to PATH**, then restart VS Code.
- If `streamlit` is not recognized, activate `.venv` and run `python -m streamlit run app.py`.
- If packages fail to install, check your internet connection and Python version.
- If a custom CSV fails, check column names and date formats.
