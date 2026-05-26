def roberts_flores_ahs(graph):
    V = graph.V
    path = [-1] * V
    path[0] = 1
    visited = [False] * (V + 1)
    visited[1] = True

    def is_valid(v, pos):
        if graph.matrix[path[pos - 1]][v] == 0:
            return False
        if visited[v]:
            return False
        return True

    def solve(pos):
        if pos == V:
            if graph.matrix[path[pos - 1]][path[0]] == 1:
                return True
            return False

        for v in range(2, V + 1):
            if is_valid(v, pos):
                path[pos] = v
                visited[v] = True
                if solve(pos + 1):
                    return True
                visited[v] = False
                path[pos] = -1
        return False

    if solve(1):
        return path + [path[0]]
    return None

def roberts_flores_ahg(graph):
    V = graph.V
    path = [-1] * V
    path[0] = 1
    visited = [False] * (V + 1)
    visited[1] = True

    def get_successors(u):
        succ = []
        for e in range(graph.current_edge):
            if graph.matrix[u][e] == 1:
                for v in range(1, V + 1):
                    if graph.matrix[v][e] == -1:
                        succ.append(v)
                        break
        return succ

    def solve(pos):
        if pos == V:
            succ = get_successors(path[pos - 1])
            if path[0] in succ:
                return True
            return False

        for v in get_successors(path[pos - 1]):
            if not visited[v]:
                path[pos] = v
                visited[v] = True
                if solve(pos + 1):
                    return True
                visited[v] = False
                path[pos] = -1
        return False

    if solve(1):
        return path + [path[0]]
    return None