import random
import os

def generate_undirected_simple(V, s):
    max_edges = (V * (V - 1)) // 2
    E = int(max_edges * (s / 100.0))
    edges = set()
    while len(edges) < E:
        u = random.randint(1, V)
        v = random.randint(1, V)
        if u != v:
            if u > v:
                u, v = v, u
            edges.add((u, v))
    return list(edges)

def generate_directed_multigraph(V, s):
    max_edges = V * (V - 1)
    E = int(max_edges * (s / 100.0))
    edges = []
    for _ in range(E):
        u = random.randint(1, V)
        v = random.randint(1, V)
        while u == v:
            v = random.randint(1, V)
        edges.append((u, v))
    return edges

def save_graph(V, edges, filepath):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w') as f:
        f.write(f"{V} {len(edges)}\n")
        for u, v in edges:
            f.write(f"{u} {v}\n")