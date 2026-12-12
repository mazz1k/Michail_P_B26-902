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


def shortest_path(graph: dict[str, list[str]], start: str, end: str):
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
put_in = shortest_path(grath, 'A', 'F')
print(f'Кратчайший путь от операции A до операции F: {" → ".join(put_in)}')
print(f'Количество переходов: {len(put_in)-1}')


"""Проверить существование маршрута от операции A до операции G"""
if shortest_path(grath, 'A', 'G'):
    print('Путь от A до G существует')
else:
    print('Путь от A до G не существует')

"""Проверить существование маршрута от операции F до операции A."""
if shortest_path(grath, 'F', 'A'):
    print('Путь от F до A существует')
else:
    print('Путь от F до A не существует')



