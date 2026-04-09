# Графты список смежности аркылуу беребиз
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

print("Граф задан:", graph)

# задача 2
def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set()  # посещённый вершина

    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs_recursive(graph, neighbor, visited)

# задача 3
print("DFS (рекурсивный):")
dfs_recursive(graph, 'A')


# задача 4
def dfs_stack(graph, start):
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            # Кошуналарды стекке кошобуз
            for neighbor in (graph[node]):
                stack.append(neighbor)

# задача 5
print("\nDFS (со стеком):")
dfs_stack(graph, 'A')
