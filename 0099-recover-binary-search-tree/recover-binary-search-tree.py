1class Solution:
2    def numTrees(self, n: int) -> int:
3        dp = [0] * (n + 1)
4        dp[0] = 1
5        dp[1] = 1
6
7        for nodes in range(2, n + 1):
8            for root in range(1, nodes + 1):
9                dp[nodes] += dp[root - 1] * dp[nodes - root]
10
11        return dp[n]
12