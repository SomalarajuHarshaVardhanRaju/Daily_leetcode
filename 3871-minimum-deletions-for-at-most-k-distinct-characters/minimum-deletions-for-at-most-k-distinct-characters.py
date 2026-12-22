class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        frequencies = sorted(freq.values(), reverse=True)

        return sum(frequencies[k:])
