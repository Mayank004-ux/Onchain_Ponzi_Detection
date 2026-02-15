def calculate_risk(anomaly_flag, centrality, ml_probability, diligence_score):
    """
    Weighted risk scoring model
    """
    return round(
        (0.3 * anomaly_flag) +
        (0.25 * centrality) +
        (0.3 * ml_probability) +
        (0.15 * diligence_score),
        2
    )