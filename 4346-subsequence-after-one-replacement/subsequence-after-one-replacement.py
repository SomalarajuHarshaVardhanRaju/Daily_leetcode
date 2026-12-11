class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # pre[i]: next free index in t after matching s[0:i] greedily from the left
        # (INF if impossible)
        INF = m + 1
        pre = [INF] * (n + 1)
        pre[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pre[i + 1] = j

        # suf[i]: largest start index in t such that s[i:] matches t[suf[i]:] greedily
        # from the right (-1 if impossible); suf[n] = m
        suf = [-1] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        # no replacement needed
        if pre[n] != INF:
            return True

        # replace s[i]: need a free slot in t between prefix match and suffix match
        for i in range(n):
            if pre[i] != INF and suf[i + 1] != -1 and pre[i] < suf[i + 1]:
                return True
        return False