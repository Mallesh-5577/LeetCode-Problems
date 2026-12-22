class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        nums=numbers
        left = 0
        right = len(nums)-1
        for i in range(len(nums)):
            res = nums[left]+nums[right]
            if target==res:
                return left+1,right+1
                break
            if res<target:
                left+=1
            else:
                right-=1
        return res