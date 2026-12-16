class Solution(object):
    def canAliceWin(self, nums):
        
        s_sum = 0
        d_sum = 0
        max_sum = True

        for i in range(len(nums)):
            if nums[i] < 10:
                s_sum+=nums[i]
            else:
                d_sum += nums[i]
        
        if s_sum == d_sum:
            max_sum = False
        
        return max_sum
        