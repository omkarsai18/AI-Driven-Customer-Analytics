import plotly.express as px
import plotly.figure_factory as ff

def cluster_scatter(df):
    fig = px.scatter(
        df,
        x="AnnualIncome",
        y="SpendingScore",
        color="Cluster",
        size="PurchaseFrequency",
        hover_data=["Age", "Gender"],
        title="Customer Segmentation"
    )
    return fig


def cluster_pie(df):
    cluster_counts = df["Cluster"].value_counts().reset_index()
    cluster_counts.columns = ["Cluster", "Count"]

    fig = px.pie(
        cluster_counts,
        names="Cluster",
        values="Count",
        title="Cluster Distribution"
    )
    return fig


def gender_chart(df):
    return px.histogram(
        df,
        x="Gender",
        color="Gender",
        title="Gender Distribution"
    )


def age_chart(df):
    return px.histogram(
        df,
        x="Age",
        nbins=20,
        title="Age Distribution"
    )


def income_chart(df):
    return px.histogram(
        df,
        x="AnnualIncome",
        nbins=20,
        title="Income Distribution"
    )


def spending_chart(df):
    return px.histogram(
        df,
        x="SpendingScore",
        nbins=20,
        title="Spending Score Distribution"
    )


def purchase_box(df):
    return px.box(
        df,
        x="Cluster",
        y="PurchaseFrequency",
        color="Cluster",
        title="Purchase Frequency by Cluster"
    )


def correlation_heatmap(df):

    corr = df[
        [
            "Age",
            "AnnualIncome",
            "SpendingScore",
            "PurchaseFrequency",
            "OnlineVisits"
        ]
    ].corr()

    fig = ff.create_annotated_heatmap(
        z=corr.values,
        x=list(corr.columns),
        y=list(corr.index),
        annotation_text=corr.round(2).values,
        showscale=True
    )

    fig.update_layout(
        title="Correlation Heatmap"
    )

    return fig