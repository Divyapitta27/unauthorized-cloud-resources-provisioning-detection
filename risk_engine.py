def calculate_risk(data):

    risk_scores = []

    for _, row in data.iterrows():

        risk = 0

        if row['cost'] > 2:
            risk += 40

        if row['role'] == 2:  # Intern (encoded)
            risk += 30

        if row['anomaly'] == -1:
            risk += 50

        risk_scores.append(risk)

    data['risk_score'] = risk_scores

    return data