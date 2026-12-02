def base_three_digits(n):
    if n <= 0:
        return -1

    count = 0

    while n % 3 == 0:
        n //= 3
        count += 1

    if n == 1:
        return count

    return -1


n = int(input("Enter a number: "))
print(base_three_digits(n))