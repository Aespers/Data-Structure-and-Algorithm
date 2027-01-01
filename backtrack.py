def backtrack(path):

    if len(path) == 2:
        print(path)
        return

    for choice in [0, 1]:

        path.append(choice)

        backtrack(path)

        path.pop()


backtrack([])
