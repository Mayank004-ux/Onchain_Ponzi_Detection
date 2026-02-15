def generate_alert(wallet, risk_score):
    """
    Early warning alert system
    """
    if risk_score >= 0.75:
        level = "HIGH"
        message = "High probability of Ponzi behavior"
    elif risk_score >= 0.45:
        level = "MEDIUM"
        message = "Suspicious wallet activity detected"
    else:
        level = "LOW"
        message = "No immediate risk"

    return {
        "wallet": wallet,
        "risk_level": level,
        "risk_score": round(risk_score, 2),
        "message": message
    }