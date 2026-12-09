def get_value(i, j):
    if j < 0 or j > i:
        return 0

    row = [1]

    for _ in range(i):
        new_row = [1]

        for k in range(1, len(row)):
            new_row.append(row[k - 1] + row[k])

        new_row.append(1)
        row = new_row

    return row[j]


i = int(input("Enter row i: "))
j = int(input("Enter position j: "))

print(get_value(i, j))