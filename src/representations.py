import os

class AdjacencyMatrix:
    def __init__(self, V):
        self.V = V
        self.matrix = [[0] * (V + 1) for i in range(V + 1)]
        self.E = 0

    def add_edge(self, u, v):
        self.matrix[u][v] = 1
        self.matrix[v][u] = 1
        self.E += 1

    def remove_edge(self, u, v):
        self.matrix[u][v] = 0
        self.matrix[v][u] = 0
        self.E -= 1

class IncidenceMatrix:
    def __init__(self, V, E_max):
        self.V = V
        self.E_max = E_max
        self.matrix = [[0] * E_max for i in range(V + 1)]
        self.current_edge = 0

    def add_edge(self, u, v):
        if self.current_edge < self.E_max:
            self.matrix[u][self.current_edge] = 1
            self.matrix[v][self.current_edge] = -1
            self.current_edge += 1

    def remove_edge_by_index(self, e):
        for v in range(1, self.V + 1):
            self.matrix[v][e] = 0

def load_graph(filepath, graph_type):
    with open(filepath, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]
    V, E = map(int, lines[0].split())
    
    if graph_type in ('AHS', 'AES'):
        graph = AdjacencyMatrix(V)
        for i in range(1, E + 1):
            if i < len(lines):
                u, v = map(int, lines[i].split())
                graph.add_edge(u, v)
    elif graph_type in ('AHG', 'AEG'):
        graph = IncidenceMatrix(V, E)
        for i in range(1, E + 1):
            if i < len(lines):
                u, v = map(int, lines[i].split())
                graph.add_edge(u, v)
    return graph