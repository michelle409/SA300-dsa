def is_power_of_four(n):
    if n <= 0:
        return False

    # Exactly one bit must be set
    if (n & (n - 1)) != 0:
        return False

    # The set bit must be in an even position
    return (n & 0x55555555) != 0


n = int(input("Enter a number: "))
print(is_power_of_four(n))