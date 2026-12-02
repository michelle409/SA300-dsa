def is_power_of_four(n):
    if n <= 0:
        return False

    if n == 1:
        return True

    if n % 4 != 0:
        return False

    return is_power_of_four(n // 4)


n = int(input("Enter a number: "))
print(is_power_of_four(n))