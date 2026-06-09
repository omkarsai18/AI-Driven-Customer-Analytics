import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.data_preprocessing import load_data, preprocess
from utils.clustering import train_model

from utils.visualizations import (
    cluster_scatter,
    cluster_pie,
    gender_chart,
    age_chart,
    income_chart,
    spending_chart,
    purchase_box,
    correlation_heatmap
)

st.title("📊 Customer Segmentation")

# Load Data
df = load_data()

# Preprocess Data
scaled_data = preprocess(df)

# Train KMeans
clusters = train_model(scaled_data)

# Add Cluster Column
df["Cluster"] = clusters

# Sidebar Filter
selected_clusters = st.sidebar.multiselect(
    "Select Cluster",
    sorted(df["Cluster"].unique()),
    default=sorted(df["Cluster"].unique())
)

filtered_df = df[
    df["Cluster"].isin(selected_clusters)
]

# Metrics
c1, c2, c3, c4 = st.columns(4)

c1.metric("Customers", len(filtered_df))
c2.metric(
    "Avg Income",
    round(filtered_df["AnnualIncome"].mean(), 2)
)
c3.metric(
    "Avg Spending",
    round(filtered_df["SpendingScore"].mean(), 2)
)
c4.metric(
    "Avg Visits",
    round(filtered_df["OnlineVisits"].mean(), 2)
)

st.divider()

# Main Scatter Chart
st.plotly_chart(
    cluster_scatter(filtered_df),
    use_container_width=True
)

# Pie and Gender
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        cluster_pie(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        gender_chart(filtered_df),
        use_container_width=True
    )

# Age and Income
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        age_chart(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        income_chart(filtered_df),
        use_container_width=True
    )

# Spending and Purchase
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        spending_chart(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        purchase_box(filtered_df),
        use_container_width=True
    )

# Heatmap
st.plotly_chart(
    correlation_heatmap(filtered_df),
    use_container_width=True
)

# Cluster Summary
st.subheader("Cluster Summary")

summary = filtered_df.groupby("Cluster").agg({
    "AnnualIncome": "mean",
    "SpendingScore": "mean",
    "PurchaseFrequency": "mean",
    "OnlineVisits": "mean"
}).round(2)

st.dataframe(
    summary,
    use_container_width=True
)

# Raw Data
st.subheader("Customer Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# Download
csv = filtered_df.to_csv(index=False)

st.download_button(
    "Download Segmented Data",
    csv,
    file_name="customer_segments.csv",
    mime="text/csv"
)