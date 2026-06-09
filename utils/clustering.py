from sklearn.cluster import KMeans
import joblib

def train_model(data):

    model = KMeans(
        n_clusters=4,
        random_state=42,
        n_init=10
    )

    clusters = model.fit_predict(data)

    joblib.dump(
        model,
        "models/kmeans_model.pkl"
    )

    return clusters