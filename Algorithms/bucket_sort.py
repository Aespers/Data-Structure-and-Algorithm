arr = [11, 2, 6, 34, 1, 7, 4, 9, 21]


def bucket_sort(arr):

    if len(arr) <= 1:
        return arr

    largest = max(arr)
    smallest = min(arr)

    bucket_count = len(arr)
