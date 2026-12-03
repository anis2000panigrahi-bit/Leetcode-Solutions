class Solution(object):
    def canJump(self, nums):
        maximum = 0

        for i in range(len(nums)):

            if i > maximum:
                return False

            maximum = max(maximum, i + nums[i])

        return True



        