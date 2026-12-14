class Solution(object):
    def numberGame(self, nums):
        nums.sort()
        res = []
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if i%2==0 and j==i+1:
                    res.append(nums[j])
                    res.append(nums[i])
        
        return res
