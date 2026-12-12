from collections import deque


vertices = ["A", "B", "C", "D", "E", "F", "G"]
edges = [
    ("A", "B"), ("A", "C"),
    ("B", "D"), ("B", "E"),
    ("C", "E"), ("D", "F"),
    ("E", "F"), ("D", "B"),
]
""" Список смежности"""
grath = {v: [] for v in vertices}

for a, b in edges:
    grath[a].append(b)
for v in grath:
    print(f"{v}: {grath[v]}")


"""Матрица смежности"""
print(' ', ' '.join(vertices))
for a in vertices:
    con = []
    for b in vertices:
        if (a, b) in edges:
            con.append('1')
        else:
            con.append('0')
    print(a, ' '.join(con))

"""Количество входящих и исходящих рёбер вершины B"""
in_degree = sum(1 for _, end in edges if end == "B")
out_degree = len(grath["B"])
print(f"Входящие рёбра B: {in_degree}, исходящие рёбра B: {out_degree}")

"""изолированные вершины"""
ver = [v for v in vertices if sum(1 for a,b in edges if a == v or b == v) == 0]
print(f"Изолированные вершины: {''.join(ver)}")


"""Поиск цикла"""
def bfs_path(graph: dict[str, list[str]], start: str, end: str):
    """Кратчайший маршрут от start до end или None, если пути нет."""
    if start == end:
        return [start]
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nb in graph.get(node, []):
            if nb not in parent:
                parent[nb] = node
                if nb == end:                    # дошли — собираем маршрут
                    route = [end]
                    while parent[route[-1]] is not None:
                        route.append(parent[route[-1]])
                    return list(reversed(route))
                queue.append(nb)
    return None

def has_cycle(graph: dict[str, list[str]]):
    """Ищет цикл в ориентированном графе. Возвращает пример или None."""
    for u, adj in graph.items():
        for v in adj:                     # ребро u → v
            back = bfs_path(graph, v, u)  # можно ли из v вернуться в u?
            if back is not None:
                return back + [v]         # v → ... → u → v
    return None


cycle = has_cycle(grath)
print("цикл:", " → ".join(cycle) if cycle else None)


