import numpy as np
from src.embed import embed_query
from src.graph import G

def cosine(a, b):
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def vector_search(query, top_k=3):
    q_emb = embed_query(query)

    scores = []
    for node, data in G.nodes(data=True):
        score = cosine(q_emb, data["embedding"])
        scores.append((node, score))

    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:top_k]

def graph_expand(nodes):
    expanded = set(nodes)

    for node, _ in nodes:
        neighbors = G.neighbors(node)
        for n in neighbors:
            expanded.add((n, 0))

    return list(expanded)