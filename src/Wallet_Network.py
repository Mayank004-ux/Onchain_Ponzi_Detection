
import networkx as nx

def build_wallet_graph(df):
    G = nx.DiGraph()
    for _, row in df.iterrows():
        G.add_edge(row['from'], row['to'], weight=row['amount'])
    return G

def centrality_scores(G):
    return nx.degree_centrality(G)