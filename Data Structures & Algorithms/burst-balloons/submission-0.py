class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        a = [1] + nums + [1]
        n = len(a)
        dp = [[0] * n for _ in range(n)]

        for length in range(2, n):              # length = r - l
            for l in range(n - length):
                r = l + length
                for k in range(l + 1, r):       # last balloon to burst
                    coins = dp[l][k] + dp[k][r] + a[l] * a[k] * a[r]
                    dp[l][r] = max(dp[l][r], coins)

        return dp[0][n - 1]