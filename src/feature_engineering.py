import pandas as pd

def extract_features(df):
    features = df.groupby('wallet').agg(
        total_received=('amount', 'sum'),
        tx_count=('amount', 'count'),
        avg_amount=('amount', 'mean')
    ).reset_index()
    return features