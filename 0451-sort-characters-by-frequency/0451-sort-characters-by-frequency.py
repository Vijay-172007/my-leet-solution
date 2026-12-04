class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}

        for i in s:
            freq[i] = freq.get(i, 0) + 1

        res = ""

        for i in sorted(freq, key=freq.get, reverse=True):
            res += i * freq[i]

        return res    