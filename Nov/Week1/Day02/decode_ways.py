def num_decodings(s):
    if not s or s[0] == "0":
        return 0

    n = len(s)
    dp = [0] * (n + 1)

    dp[n] = 1
    dp[n - 1] = 1

    for i in range(n - 2, -1, -1):
        if s[i] == "0":
            continue

        dp[i] = dp[i + 1]

        if 10 <= int(s[i:i + 2]) <= 26:
            dp[i] += dp[i + 2]

    return dp[0]


s = input("Enter string: ")
print(num_decodings(s))