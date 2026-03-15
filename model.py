from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import LabelEncoder

def detect_anomalies(data):

    le = LabelEncoder()

    for col in ['user','role','resource_type','region']:
        data[col] = le.fit_transform(data[col])

    features = data[['user','role','resource_type','cost']]

    model = IsolationForest(
        n_estimators=120,
        contamination=0.1,
        random_state=42
    )

    data['anomaly'] = model.fit_predict(features)

    return data