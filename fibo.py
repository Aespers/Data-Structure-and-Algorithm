'''
edges = [[0, 1], [1, 2], [0, 3], [3, 4], [
    3, 6], [3, 7], [4, 2], [4, 5], [5, 2]]

# Number of nodes
n = 8


def convert_list(arr):
    d = {}

    for vertex in range(n):
        d[vertex] = []

    for u, v in edges:
        d[u].append(v)

    return d


graph = convert_list(edges)


def dfs(node, seen=None):

    if seen == None:
        seen = set()

    seen.add(node)
    print(node)

    for i in graph[node]:
        if i not in seen:
            dfs(i, seen)
'''

fib_cache = {}


def fib(n):

    val = 0
    if n in fib_cache:
        return fib_cache[n]

    if n == 1:
        return 1
    elif n == 2:
        return 1
    else:
        val = fib(n-2) + fib(n-1)
        fib_cache[n] = val
        return val


for i in range(1, 101):
    print(i, ":", fib(i))


def fib_i(n):

    # Create the dictionary to store all the calculated values
    dic = {}
    dic[1] = 1
    dic[2] = 1

    for i in range(3, n + 1):
        dic[i] = dic[i - 1] + dic[i - 2]

    return dic[n]
