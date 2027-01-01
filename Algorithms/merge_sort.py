arr = [11, 2, 6, 34, 1, 7, 4, 9, 21]


# Uses single function, but takes up more space complexity
def merge_sort(arr):

    if len(arr) <= 1:
        return arr
    else:
        left_arr = arr[:len(arr)//2]
        right_arr = arr[len(arr)//2:]

        left_arr = merge_sort(left_arr)
        right_arr = merge_sort(right_arr)

        sorted = []
        i = 0  # Keep track of left array
        j = 0  # Keep track of right array

        while i < len(left_arr) and j < len(right_arr):
            if left_arr[i] > right_arr[j]:
                sorted.append(right_arr[j])
                j += 1
            else:
                sorted.append(left_arr[i])
                i += 1

        sorted.extend(left_arr[i:])
        sorted.extend(right_arr[j:])

    return sorted


print(merge_sort(arr))
