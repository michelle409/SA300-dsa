def climb_stairs(n, memo=None):
    if n < 0:
        return 0

    if n == 0 or n == 1:
        return 1

    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    memo[n] = climb_stairs(n - 1, memo) + climb_stairs(n - 2, memo)

    return memo[n]


def climb_stairs_dp(n):
    if n <= 1:
        return 1

    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


n = int(input("Enter number of stairs: "))
print("Recursive:", climb_stairs(n))
print("DP:", climb_stairs_dp(n))