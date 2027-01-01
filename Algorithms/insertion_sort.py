def insertion_sort(s: list):
    for i in range(1, len(s)):
        j = i
        while j > 0 and s[j] < s[j - 1]:
            s[j], s[j - 1] = s[j - 1], s[j]
            j = j-1
    return s


s = [13, 7, 9, 4, 6, 5, 10]
print(insertion_sort(s))
