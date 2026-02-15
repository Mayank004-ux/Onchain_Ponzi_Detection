import matplotlib.pyplot as plt

def plot_risk(wallets, scores):
    plt.figure(figsize=(10,5))
    plt.bar(wallets, scores)
    plt.axhline(0.7, linestyle="--", label="High Risk Threshold")
    plt.axhline(0.4, linestyle="--", label="Medium Risk Threshold")
    plt.ylabel("Risk Score")
    plt.xlabel("Wallet Address")
    plt.title("Wallet Risk Assessment Dashboard")
    plt.legend()
    plt.tight_layout()
    plt.show()