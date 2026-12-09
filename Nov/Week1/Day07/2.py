def reverse_words(s):
    words = s.split()

    def reverse_list(arr, left, right):
        if left >= right:
            return

        arr[left], arr[right] = arr[right], arr[left]
        reverse_list(arr, left + 1, right - 1)

    reverse_list(words, 0, len(words) - 1)

    return " ".join(words)


s = input("Enter a sentence: ")
print(reverse_words(s))