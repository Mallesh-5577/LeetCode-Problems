class Solution(object):
    def removeElement(self, nums, val):
        
        res = []
        for i in range(len(nums)):
            if val!=nums[i]:
                res.append(nums[i])
        nums[:len(res)] = res
        return len(res)
        