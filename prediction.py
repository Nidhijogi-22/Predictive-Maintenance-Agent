def predict_failure(data):
    risk_score = 0

    if data["temperature"] > 90:
        risk_score += 30
    elif data["temperature"] > 80:
        risk_score += 15

    if data["vibration"] > 70:
        risk_score += 30
    elif data["vibration"] > 50:
        risk_score += 15

    if data["pressure"] > 65 or data["pressure"] < 35:
        risk_score += 15

    if data["running_hours"] > 400:
        risk_score += 10

    probability = min(risk_score / 100, 1.0)

    if probability < 0.3:
        level = "LOW"
    elif probability < 0.6:
        level = "MEDIUM"
    else:
        level = "HIGH"

    return probability, level
