from pathlib import Path
import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_data():

    BASE_DIR = Path(__file__).resolve().parent.parent

    csv_path = BASE_DIR / "database" / "customer_data.csv"

    return pd.read_csv(csv_path)

def preprocess(df):

    features = [
        "Age",
        "AnnualIncome",
        "SpendingScore",
        "PurchaseFrequency",
        "OnlineVisits"
    ]

    scaler = StandardScaler()

    return scaler.fit_transform(df[features])