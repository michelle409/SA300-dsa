def is_perfect_number(n):
    if n <= 1:
        return False

    total = 1
    i = 2

    while i * i <= n:
        if n % i == 0:
            total += i

            if i != n // i:
                total += n // i

        i += 1

    return total == n


n = int(input("Enter a number: "))
print(is_perfect_number(n))