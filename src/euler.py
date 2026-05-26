import copy

def fleury_aes(graph_orig):
    graph = copy.deepcopy(graph_orig)
    V = graph.V
    E = graph.E
    path = []

    def dfs(u):
        for v in range(1, V + 1):
            if graph.matrix[u][v] == 1:
                graph.remove_edge(u, v)
                dfs(v)
        path.append(u)

    dfs(1)
    if len(path) == E + 1:
        return path[::-1]
    return None

def fleury_aeg(graph_orig):
    graph = copy.deepcopy(graph_orig)
    V = graph.V
    E = graph.current_edge
    path = []

    def get_outgoing(u):
        edges = []
        for e in range(E):
            if graph.matrix[u][e] == 1:
                for v in range(1, V + 1):
                    if graph.matrix[v][e] == -1:
                        edges.append((e, v))
                        break
        return edges

    def dfs(u):
        outgoing = get_outgoing(u)
        for e, v in outgoing:
            if graph.matrix[u][e] == 1:
                graph.remove_edge_by_index(e)
                dfs(v)
        path.append(u)

    dfs(1)
    if len(path) == E + 1:
        return path[::-1]
    return None