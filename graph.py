# Array of edges


from collections import deque
n = 8

edges = [[0, 1], [1, 2], [0, 3], [3, 4], [
    3, 6], [3, 7], [4, 2], [4, 5], [5, 2]]


def convert_matrix(arr):
    m = []

    for i in range(len(edges)):
        m.append([0] * n)

    for u, v in edges:
        m[u][v] = 1


def convert_list(arr):
    d = {}

    for vertex in range(n):
        d[vertex] = []

    for u, v in edges:
        d[u].append(v)

    return d


graph = convert_list(edges)

print(graph)


def dfs_recursive(node, seen=None):

    if seen == None:
        seen = set()

    seen.add(node)
    print(node)

    for i in graph[node]:
        if i not in seen:
            dfs_recursive(i, seen)


dfs_recursive(0)


def dfs_iterate(node, seen=None):

    if seen == None:
        seen = set()

    stack = [node]
    seen.add(node)

    while len(stack) != 0:
        node = stack.pop()
        print(node)
        for i in graph[node]:
            if i not in seen:
                seen.add(i)
                stack.append(i)


print("\n\n\n\n")
dfs_iterate(0)


def bfs(node, seen=None):

    if seen == None:
        seen = set()

    queue = deque()
    queue.append(node)
    seen.add(node)

    while queue:
        node = queue.popleft()
        print(node)
        for i in graph[node]:
            if i not in seen:
                seen.add(i)
                queue.append(i)


print("\n\n\n\n")
bfs(0)
