def due_diligence_checks(wallet_features, centrality):
    """
    Rule-based due diligence checklist
    """
    checklist = {
        "high_transaction_volume": wallet_features["tx_count"] > 100,
        "abnormally_high_inflow": wallet_features["total_received"] > 10_000,
        "high_network_control": centrality > 0.15,
        "unsustainable_activity": wallet_features["avg_amount"] > 500
    }

    score = sum(checklist.values()) / len(checklist)
    return checklist, score