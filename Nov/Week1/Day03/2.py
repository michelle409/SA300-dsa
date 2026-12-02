def is_power_of_three(n):
    if n <= 0:
        return False

    if n == 1:
        return True

    if n % 3 != 0:
        return False

    return is_power_of_three(n // 3)


n = int(input("Enter a number: "))
print(is_power_of_three(n))