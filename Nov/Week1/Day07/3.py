def reverse_string(s, k):
    chars = list(s)

    def reverse_part(left, right):
        if left >= right:
            return

        chars[left], chars[right] = chars[right], chars[left]
        reverse_part(left + 1, right - 1)

    for i in range(0, len(chars), 2 * k):
        left = i
        right = min(i + k - 1, len(chars) - 1)

        reverse_part(left, right)

    return "".join(chars)


s = input("Enter string: ")
k = int(input("Enter k: "))

print(reverse_string(s, k))