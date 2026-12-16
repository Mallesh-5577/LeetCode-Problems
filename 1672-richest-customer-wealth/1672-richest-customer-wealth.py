class Solution(object):
    def maximumWealth(self, accounts):

        nums = accounts
        
        lar_sum = 0
        for i in range(len(nums)):
            total = 0
            for j in range(len(nums[i])):
                total += nums[i][j]
            
            if total > lar_sum:
                lar_sum = total

        return lar_sum
        