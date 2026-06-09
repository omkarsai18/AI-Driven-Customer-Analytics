import streamlit as st
import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from utils.data_preprocessing import load_data

st.set_page_config(
    page_title="Dashboard",
    layout="wide"
)

st.title("📈 Customer Analytics Dashboard")

# Load Data
df = load_data()

# KPIs
total_customers = len(df)
avg_income = round(df["AnnualIncome"].mean(), 2)
avg_spending = round(df["SpendingScore"].mean(), 2)
avg_visits = round(df["OnlineVisits"].mean(), 2)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Customers",
    total_customers
)

c2.metric(
    "Avg Income",
    f"${avg_income}"
)

c3.metric(
    "Avg Spending Score",
    avg_spending
)

c4.metric(
    "Avg Online Visits",
    avg_visits
)

st.divider()

# Dataset Preview
st.subheader("Customer Dataset")

st.dataframe(
    df,
    use_container_width=True
)

st.divider()

# Summary Statistics
st.subheader("Dataset Statistics")

st.dataframe(
    df.describe(),
    use_container_width=True
)

# Download Dataset
csv = df.to_csv(index=False)

st.download_button(
    label="Download Dataset",
    data=csv,
    file_name="customer_data.csv",
    mime="text/csv"
)