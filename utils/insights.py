def customer_insights(df):

    return {
        "Customers": len(df),
        "Average Income": round(
            df["AnnualIncome"].mean(),2
        ),
        "Average Spending": round(
            df["SpendingScore"].mean(),2
        )
    }