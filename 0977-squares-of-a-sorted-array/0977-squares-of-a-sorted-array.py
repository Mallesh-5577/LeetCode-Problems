class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums1 = []
        for i in range(len(nums)):
            nums1.append(nums[i]**2)
        
        nums1.sort()

        return nums1