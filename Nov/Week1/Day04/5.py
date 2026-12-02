def trailing_zeroes(n):
    count = 0

    while n >= 5:
        n //= 5
        count += n

    return count


n = int(input("Enter a number: "))
print(trailing_zeroes(n))