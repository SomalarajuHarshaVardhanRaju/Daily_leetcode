from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # Read a number from s1 (adds to diff)
            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True

            # Read a number from s2 (subtracts from diff)
            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True

            # Letters
            if diff == 0:
                if i < n and j < m and s1[i].isalpha() and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
            elif diff > 0:
                # s1 is ahead: a letter in s2 consumes one pending char
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)
            else:
                # s2 is ahead: a letter in s1 consumes one pending char
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            return False

        return dfs(0, 0, 0)