from quick_sort import quick_sort

a = [5, 3, 7, 10, -2, 13, -11, 9, 4]


def binary_search(arr, target):

    n = len(arr)
    l = 0
    r = n - 1

    while l <= r:
        m = (r + l) // 2

        if target < arr[m]:
            r = m - 1
        elif target > arr[m]:
            l = m + 1
        else:
            return f"The item is at {m}th position"


a = quick_sort(a)
print(a)

print(binary_search(a, 10))
