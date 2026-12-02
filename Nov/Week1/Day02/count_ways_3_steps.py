def count_ways(n):
    if n < 0:
        return 0

    dp = [0] * (n + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        for jump in range(1, 4):
            if i - jump >= 0:
                dp[i] += dp[i - jump]

    return dp[n]


n = int(input("Enter n: "))
print(count_ways(n))