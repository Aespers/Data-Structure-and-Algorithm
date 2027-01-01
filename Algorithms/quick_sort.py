

def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = len(arr) - 1

    less = []
    more = []

    for i in range(len(arr) - 1):
        if arr[i] < arr[pivot]:
            less.append(arr[i])
        else:
            more.append(arr[i])

    return quick_sort(less) + [arr[pivot]] + quick_sort(more)
