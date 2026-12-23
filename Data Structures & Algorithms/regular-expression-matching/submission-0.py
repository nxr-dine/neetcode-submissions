class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        for i in range(m + 1):
            for j in range(1, n + 1):
                if p[j-1] == '*':
                    zero = dp[i][j-2]
                    more = i > 0 and p[j-2] in (s[i-1], '.') and dp[i-1][j]
                    dp[i][j] = zero or more
                else:
                    dp[i][j] = i > 0 and p[j-1] in (s[i-1], '.') and dp[i-1][j-1]

        return dp[m][n]