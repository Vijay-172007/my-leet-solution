class Solution:
    def getPermutation(self, n: int, k: int) -> str:

        nums = [str(i) for i in range(1, n + 1)]

        k = k - 1
        result = ""

        fact = 1

        for i in range(1, n):
            fact = fact * i

        while n > 0:

            index = k // fact

            result += nums[index]

            nums.pop(index)

            k = k % fact

            n -= 1

            if n > 0:
                fact = fact // n

        return result