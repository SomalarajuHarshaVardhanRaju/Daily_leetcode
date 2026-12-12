from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        idx = sorted(range(n), key=lambda i: nums[i])
        cand = set(idx[:2] + idx[-2:])          # up to 4 distinct indices
        vals = [nums[i] for i in cand]

        best = float('-inf')
        worst = float('inf')
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                p = vals[i] * vals[j]
                best = max(best, p)
                worst = min(worst, p)

        return 10**5 * max(best, -worst)