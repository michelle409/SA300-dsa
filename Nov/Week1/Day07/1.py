def reverse_string(s):
    def helper(left, right):
        if left >= right:
            return

        s[left], s[right] = s[right], s[left]

        helper(left + 1, right - 1)

    helper(0, len(s) - 1)
    return s


chars = list(input("Enter a string: "))
print("Reversed:", "".join(reverse_string(chars)))