from data_ingestion import load_transactions
from feature_engineering import extract_features
from Anomaly_Detection import zscore_anomaly
from Wallet_Network import build_wallet_graph, centrality_scores
from due_diligence import due_diligence_checks
from risk_scoring import calculate_risk
from alert_engine import generate_alert
from Machine_learner_classifier import load_model, predict


def main():
    print("Starting On-Chain Ponzi Detection System...\n")

    # Load data
    df = load_transactions("data/raw_transactions.csv")

    # Feature extraction
    features = extract_features(df)

    # Graph analysis
    graph = build_wallet_graph(df)
    centrality = centrality_scores(graph)

    # Load ML model
    model = load_model()

    alerts = []

    # Loop through wallets
    for _, row in features.iterrows():

        wallet = row["wallet"]

        # Anomaly detection
        anomaly = zscore_anomaly(features["total_received"]).iloc[_]

        # Due diligence
        checklist, diligence_score = due_diligence_checks(
            row,
            centrality.get(wallet, 0)
        )

        # ML prediction
        ml_prediction = predict(model, row["total_received"])

        # Risk calculation
        risk = calculate_risk(
            anomaly_flag=int(anomaly),
            centrality=centrality.get(wallet, 0),
            ml_probability=ml_prediction,
            diligence_score=diligence_score
        )

        # Generate alert
        alert = generate_alert(wallet, risk)
        alerts.append(alert)

    print("---- Alerts ----\n")
    for a in alerts:
        print(a)


if __name__ == "__main__":
    main()