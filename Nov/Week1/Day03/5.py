def hamming_weight(n):
    count = 0

    while n > 0:
        count += n & 1
        n >>= 1

    return count


n = int(input("Enter a positive number: "))
print("Number of 1 bits:", hamming_weight(n))