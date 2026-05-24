import networkx as nx
import pickle
import os

G = nx.Graph()

def add_chunk_node(chunk_id, text, embedding):
    G.add_node(chunk_id, text=text, embedding=embedding)

def add_edge(node1, node2, weight=1.0):
    G.add_edge(node1, node2, weight=weight)

def save_graph(path="storage/graph.pkl"):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "wb") as f:
        pickle.dump(G, f)

def load_graph(path="storage/graph.pkl"):
    global G

    with open(path, "rb") as f:
        G = pickle.load(f)