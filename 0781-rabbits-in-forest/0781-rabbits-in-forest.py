class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        count = {}

        for x in answers:
            count[x] = count.get(x, 0) + 1

        total = 0

        for x, c in count.items():
            group = x + 1
            total += ((c + group - 1) // group) * group

        return total