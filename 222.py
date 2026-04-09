graph_matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]

for row in graph_matrix:
    print(row)
# задача №1

graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

for key in graph:
    print(key, ":", graph[key])
# задача №2

graph = {
    0: [1],
    1: [2],
    2: [3],
    3: [4]
}

for key in graph:
    print(key, "->", graph[key])

# задача №3


def add_edge(graph, u, v):
    graph[u].append(v)
    graph[v].append(u)

graph = {
    0: [1],
    1: [0],
    2: [],
    3: []
}

add_edge(graph, 2, 3)


# задача №4

graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

vertices = len(graph)
edges = sum(len(v) for v in graph.values()) // 2

print("Чокулар:", vertices)
print("Ребролор:", edges)
# задача №5

