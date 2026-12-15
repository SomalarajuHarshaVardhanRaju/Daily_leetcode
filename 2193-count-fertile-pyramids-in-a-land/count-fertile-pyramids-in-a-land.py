from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            dp = [row[:] for row in g]  # dp[i][j] = max pyramid height at apex (i, j)
            total = 0
            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if g[i][j]:
                        dp[i][j] = min(dp[i + 1][j - 1],
                                       dp[i + 1][j],
                                       dp[i + 1][j + 1]) + 1
                        total += dp[i][j] - 1
            return total

        return count(grid) + count(grid[::-1])