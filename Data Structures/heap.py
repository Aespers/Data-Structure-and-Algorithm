# Build a min heap
# Time: O(n), Space(1)


import heapq
a = [5, 3, 7, 10, -2, 13, -11, 9, 4]

heapq.heapify(a)

print(a)

print("======Heap push========")
heapq.heappush(a, 4)
print(a)
heapq.heappush(a, 19)
print(a)
heapq.heappush(a, -5)
print(a)
print("=======Heap pop========")
heapq.heappop(a)
print(a)


b = [15, 3, 7, 10, -2, 13, -11, 9, -20, 12]


def heapsort(arr):
    heapq.heapify(arr)

    sorted = []

    for i in range(len(arr)):
        sorted.append(heapq.heappop(arr))

    return sorted


print("=======Heap sort=========")
print(heapsort(b))
