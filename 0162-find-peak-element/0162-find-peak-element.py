class Solution(object):
    def findPeakElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        right = len(nums)-1

        for i in range(len(nums)):
            if nums[left]<nums[right]:
                res = right
                left+=1
            else:
                res = left
                right-=1

        return res