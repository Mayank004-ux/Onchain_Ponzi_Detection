from data_ingestion import load_transactions
from feature_engineering import extract_features
from Anomaly_Detection import zscore_anomaly
from Wallet_Network import build_wallet_graph, centrality_scores
from due_diligence import due_diligence_checks
from risk_scoring import calculate_risk
from alert_engine import generate_alert

df = load_transactions("data/raw_transactions.csv")
features = extract_features(df)

graph = build_wallet_graph(df)
centrality = centrality_scores(graph)

alerts = []

for _, row in features.iterrows():
    anomaly = zscore_anomaly(features["total_received"]).iloc[_]
    checklist, diligence_score = due_diligence_checks(row, centrality.get(row["wallet"], 0))

    risk = calculate_risk(
        anomaly_flag=int(anomaly),
        centrality=centrality.get(row["wallet"], 0),
        ml_probability=0.6,  # simulated model output
        diligence_score=diligence_score
    )

    alert = generate_alert(row["wallet"], risk)
    alerts.append(alert)

for a in alerts:
    print(a)