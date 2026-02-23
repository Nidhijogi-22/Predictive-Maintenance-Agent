import random


# -----------------------------
# Risk Factor Analysis
# -----------------------------
def analyze_risk_factors(data):
    reasons = []
    components = []

    if data["temperature"] > 90:
        reasons.append("Temperature critically high")
        components.append("Cooling System")
    elif data["temperature"] > 80:
        reasons.append("Temperature above normal")

    if data["vibration"] > 70:
        reasons.append("Severe vibration detected")
        components.append("Bearings")
    elif data["vibration"] > 50:
        reasons.append("Vibration rising")

    if data["pressure"] > 65:
        reasons.append("High pressure")
        components.append("Pump/Valve")
    elif data["pressure"] < 35:
        reasons.append("Low pressure")
        components.append("Hydraulics")

    if data["running_hours"] > 400:
        reasons.append("Machine heavily used")

    return reasons, list(set(components))


# -----------------------------
# Extra Intelligence
# -----------------------------
def confidence_from_probability(prob):
    if prob > 0.75:
        return "VERY HIGH"
    elif prob > 0.5:
        return "HIGH"
    elif prob > 0.3:
        return "MEDIUM"
    return "LOW"


def estimate_time_to_failure(level):
    if level == "HIGH":
        return f"{random.randint(4, 24)} hours"
    if level == "MEDIUM":
        return f"{random.randint(1, 3)} days"
    return "No immediate risk"


def estimate_cost(level):
    if level == "HIGH":
        return random.randint(800, 2000)
    if level == "MEDIUM":
        return random.randint(300, 800)
    return 0


# -----------------------------
# Smart Brain
# -----------------------------
def decide_action(data, prob, level, user_message=None):

    reasons, components = analyze_risk_factors(data)
    confidence = confidence_from_probability(prob)
    eta = estimate_time_to_failure(level)
    cost = estimate_cost(level)

    # ================= USER QUESTIONS =================
    if user_message:
        msg = user_message.lower()

        if "why" in msg:
            return {"response": f"Risk is {level} because {', '.join(reasons)}."}

        if "when fail" in msg or "eta" in msg:
            return {"response": f"Estimated time to failure: {eta}."}

        if "cost" in msg:
            return {"response": f"Estimated maintenance cost: ${cost}."}

        if "which part" in msg or "component" in msg:
            if components:
                return {"response": f"Likely affected: {', '.join(components)}."}
            return {"response": "No specific component risk detected."}

        if "safe" in msg:
            return {"response": f"Confidence level of prediction is {confidence}."}

        if "force ticket" in msg:
            return {"action": "CREATE_TICKET", "reason": "User forced ticket"}

        if "alert" in msg:
            return {"action": "SEND_ALERT", "reason": "User requested alert"}

    # ================= AUTO MODE =================
    if level == "HIGH":
        return {
            "action": "SEND_ALERT",
            "reason": ", ".join(reasons),
            "eta": eta,
            "cost": cost,
            "confidence": confidence,
        }

    if level == "MEDIUM":
        return {
            "action": "CREATE_TICKET",
            "reason": ", ".join(reasons),
            "eta": eta,
            "cost": cost,
            "confidence": confidence,
        }

    return {
        "action": "NOTHING",
        "reason": "Machine operating normally",
        "confidence": confidence,
    }
