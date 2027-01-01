def selection_sort(s: list, n):
    min = 0

    for i in range(0, n):
        min = i
        for j in range(i+1, n):
            if s[j] < s[min]:
                temp = 0
                temp = s[j]
                s[j] = s[min]
                s[min] = temp
    print(s)


s = [13, 3, 9, 4, 6, 5, 10]
selection_sort(s, len(s))
