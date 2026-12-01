class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for n in nums:
            freq[n] = freq.get(n, 0) + 1

        return sorted(freq, key=freq.get, reverse=True)[:k]
