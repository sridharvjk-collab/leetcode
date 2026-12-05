class Solution:
    def arraySign(self, nums: list[int]) -> int:
        product = 1
        for dig in nums:
            product *= dig
        if product > 0:
            return 1
        elif product < 0:
            return -1
        else:
            return 0
        