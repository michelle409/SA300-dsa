def convert_to_base_four(n):
    if n == 0:
        return "0"

    if n < 0:
        return "-" + convert_to_base_four(-n)

    result = ""

    while n > 0:
        remainder = n % 4
        result = str(remainder) + result
        n //= 4

    return result


n = int(input("Enter a number: "))
print(convert_to_base_four(n))