class Solution(object):
    def removeDuplicates(self, nums):

        if not nums:
            return 0

        left = 1
        count = 1
        for right in range(1,len(nums)):
            if nums[right]==nums[right-1]:
                count+=1
            else:
                count=1
            
            if count<=2:
                nums[left]=nums[right]
                left+=1
        
        return left