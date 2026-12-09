def sum_pascal_row(n):
    row = [1]

    for _ in range(n):
        new_row = [1]

        for j in range(1, len(row)):
            new_row.append(row[j - 1] + row[j])

        new_row.append(1)
        row = new_row

    total = 0

    for value in row:
        total += value

    return total


n = int(input("Enter row index: "))
print(sum_pascal_row(n))