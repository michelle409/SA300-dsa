def is_power_of_two(n):
    if n <= 0:
        return False

    if n == 1:
        return True

    if n % 2 != 0:
        return False

    return is_power_of_two(n // 2)


def is_power_of_two_bitwise(n):
    if n <= 0:
        return False

    return (n & (n - 1)) == 0


n = int(input("Enter a number: "))

print("Recursive:", is_power_of_two(n))
print("Bitwise:", is_power_of_two_bitwise(n))