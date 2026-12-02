def is_power_of_three_recursive(n):
    if n <= 0:
        return False

    if n == 1:
        return True

    if n % 3 != 0:
        return False

    return is_power_of_three_recursive(n // 3)


def is_power_of_three_iterative(n):
    if n <= 0:
        return False

    while n % 3 == 0:
        n //= 3

    return n == 1


n = int(input("Enter a number: "))

print("Recursive:", is_power_of_three_recursive(n))
print("Iterative:", is_power_of_three_iterative(n))