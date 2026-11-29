class Solution(object):
    def maximumWealth(self, accounts):
        maximum = 0

        for i in accounts:
            total = sum(i)
            maximum = max(maximum, total)

        return maximum