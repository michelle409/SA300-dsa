def get_row(row_index):
    row = [1]

    for i in range(row_index):
        new_row = [1]

        for j in range(1, len(row)):
            new_row.append(row[j - 1] + row[j])

        new_row.append(1)
        row = new_row

    return row


n = int(input("Enter row index: "))
print(get_row(n))